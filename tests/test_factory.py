import http.client,json,tempfile,threading,unittest
from pathlib import Path
from factory.app import init,issue_link,redeem,connect,identity,state,serve,digest
class AccessTest(unittest.TestCase):
 def setUp(self):self.temp=tempfile.TemporaryDirectory();self.path=Path(self.temp.name)/'test.sqlite3';init(self.path)
 def tearDown(self):self.temp.cleanup()
 def test_one_use_expiry_and_no_cleartext_tokens(self):
  token=issue_link(self.path,'a@example.test');session=redeem(self.path,token)
  with self.assertRaises(PermissionError):redeem(self.path,token)
  with self.assertRaises(PermissionError):redeem(self.path,issue_link(self.path,'expired@example.test',ttl=-1))
  with connect(self.path) as db:
   self.assertNotEqual(db.execute('SELECT hash FROM session').fetchone()[0],session)
   self.assertNotEqual(db.execute('SELECT hash FROM access_link LIMIT 1').fetchone()[0],token)
 def test_revocation_invalidates_existing_session(self):
  session=redeem(self.path,issue_link(self.path,'a@example.test'))
  with connect(self.path) as db:
   owner=identity(db,session);db.execute('UPDATE entitlement SET active=0 WHERE id=?',(owner,));db.commit()
   with self.assertRaises(PermissionError):identity(db,session)
 def test_http_isolation_replay_origin_and_logout(self):
  server=serve(self.path,0);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
  def request(path,data=None,cookie=None,origin=None):
   con=http.client.HTTPConnection('127.0.0.1',server.server_port);headers={'Content-Type':'application/json'}
   if cookie:headers['Cookie']=cookie
   if origin:headers['Origin']=origin
   con.request('POST' if data is not None else 'GET',path,json.dumps(data) if data is not None else None,headers);response=con.getresponse();result=(response.status,json.loads(response.read()),response.getheader('Set-Cookie'));con.close();return result
  try:
   self.assertEqual(request('/api/state')[0],401)
   token=issue_link(self.path,'alice@example.test');a=request('/api/redeem',{'token':token})
   self.assertEqual(a[0],200);self.assertIn('HttpOnly',a[2]);self.assertIn('SameSite=Strict',a[2]);cookie=a[2].split(';')[0]
   self.assertEqual(request('/api/redeem',{'token':token})[0],401)
   self.assertEqual(request('/api/day',{'day':1,'priority':'Privado Alice','note':'não compartilhar','done':True,'entitlement_id':'outro'},cookie)[0],200)
   b=request('/api/redeem',{'token':issue_link(self.path,'bob@example.test')});other=b[2].split(';')[0]
   self.assertEqual(request('/api/state',cookie=other)[1]['days'],[])
   self.assertEqual(request('/api/state',cookie=cookie)[1]['days'][0]['priority'],'Privado Alice')
   self.assertEqual(request('/api/day',{'day':99,'done':True},cookie)[0],400)
   self.assertEqual(request('/api/preferences',{'minutes':15,'goal':'Teste','start_date':'invalido'},cookie)[0],400)
   self.assertEqual(request('/api/day',{},cookie,'https://outro.test')[0],403)
   self.assertEqual(request('/api/logout',{},cookie)[0],200);self.assertEqual(request('/api/state',cookie=cookie)[0],401)
  finally:server.shutdown();server.server_close();thread.join()
if __name__=='__main__':unittest.main()
