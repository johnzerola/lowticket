"""Prova local de entrega individual. Produção: provedor de auth e webhook verificado."""
import argparse,hashlib,json,re,secrets,sqlite3,time
from datetime import date
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
STATIC=Path(__file__).parent/'static'
CATALOG=Path(__file__).resolve().parents[1]/'products/catalog.json'
COOKIE='brandos_product_session'
SESSION_TTL=7*86400

def digest(token):return hashlib.sha256(token.encode()).hexdigest()
def connect(path):
 db=sqlite3.connect(path,timeout=10);db.row_factory=sqlite3.Row;db.execute('PRAGMA foreign_keys=ON');return db

def init(path):
 Path(path).parent.mkdir(parents=True,exist_ok=True)
 with connect(path) as db:
  db.executescript('''
  CREATE TABLE IF NOT EXISTS entitlement(id TEXT PRIMARY KEY,buyer TEXT NOT NULL,product TEXT NOT NULL,active INTEGER NOT NULL DEFAULT 1,source TEXT NOT NULL DEFAULT 'local_demo',UNIQUE(buyer,product));
  CREATE TABLE IF NOT EXISTS access_link(hash TEXT PRIMARY KEY,entitlement_id TEXT NOT NULL REFERENCES entitlement(id),expires INTEGER NOT NULL,used INTEGER NOT NULL DEFAULT 0);
  CREATE TABLE IF NOT EXISTS session(hash TEXT PRIMARY KEY,entitlement_id TEXT NOT NULL REFERENCES entitlement(id),expires INTEGER NOT NULL);
  CREATE TABLE IF NOT EXISTS preferences(entitlement_id TEXT PRIMARY KEY REFERENCES entitlement(id),goal TEXT NOT NULL DEFAULT '',minutes INTEGER NOT NULL DEFAULT 15,start_date TEXT NOT NULL DEFAULT '');
  CREATE TABLE IF NOT EXISTS day_entry(entitlement_id TEXT NOT NULL REFERENCES entitlement(id),day INTEGER NOT NULL CHECK(day BETWEEN 1 AND 21),priority TEXT NOT NULL,note TEXT NOT NULL,done INTEGER NOT NULL,PRIMARY KEY(entitlement_id,day));
  ''')

def issue_link(path,buyer,ttl=900):
 if not buyer.strip() or len(buyer)>254:raise ValueError('Identificador inválido')
 token=secrets.token_urlsafe(32)
 with connect(path) as db:
  db.execute("INSERT INTO entitlement(id,buyer,product) VALUES(?,?,'rotina21') ON CONFLICT(buyer,product) DO NOTHING",(secrets.token_hex(16),buyer.strip().lower()))
  entitlement=db.execute("SELECT id,active FROM entitlement WHERE buyer=? AND product='rotina21'",(buyer.strip().lower(),)).fetchone()
  if not entitlement['active']:raise ValueError('Acesso revogado')
  db.execute('INSERT INTO access_link VALUES(?,?,?,0)',(digest(token),entitlement['id'],int(time.time())+ttl))
 return token

def redeem(path,token):
 if not isinstance(token,str) or not re.fullmatch(r'[A-Za-z0-9_-]{40,60}',token):raise PermissionError('Link inválido ou expirado')
 with connect(path) as db:
  db.execute('BEGIN IMMEDIATE')
  row=db.execute('SELECT a.*,e.active FROM access_link a JOIN entitlement e ON e.id=a.entitlement_id WHERE a.hash=?',(digest(token),)).fetchone()
  if not row or row['used'] or row['expires']<=time.time() or not row['active']:raise PermissionError('Link inválido ou expirado')
  session=secrets.token_urlsafe(32)
  db.execute('UPDATE access_link SET used=1 WHERE hash=?',(digest(token),))
  db.execute('INSERT INTO session VALUES(?,?,?)',(digest(session),row['entitlement_id'],int(time.time())+SESSION_TTL))
 return session

def identity(db,session):
 if not session:raise PermissionError('Abra seu link individual de acesso')
 row=db.execute('SELECT e.id,e.product FROM session s JOIN entitlement e ON e.id=s.entitlement_id WHERE s.hash=? AND s.expires>? AND e.active=1',(digest(session),time.time())).fetchone()
 if not row:raise PermissionError('Sessão inválida ou acesso revogado')
 return row['id']

def state(db,owner):
 preferences=db.execute('SELECT goal,minutes,start_date FROM preferences WHERE entitlement_id=?',(owner,)).fetchone()
 return {'product':'rotina21','preferences':dict(preferences) if preferences else {'goal':'','minutes':15,'start_date':''},'days':[dict(r) for r in db.execute('SELECT day,priority,note,done FROM day_entry WHERE entitlement_id=? ORDER BY day',(owner,))]}

def text(data,key,limit):
 v=data.get(key,'')
 if not isinstance(v,str) or len(v)>limit:raise ValueError('Texto inválido')
 return v.strip()

class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass # Nunca registrar links individuais ou conteúdo do diário.
 def reply(self,status,body,mime='application/json; charset=utf-8',cookie=None):
  raw=body if isinstance(body,bytes) else json.dumps(body,ensure_ascii=False).encode()
  self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(raw)))
  for k,v in {'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex, nofollow','Content-Security-Policy':"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"}.items():self.send_header(k,v)
  if cookie:self.send_header('Set-Cookie',cookie)
  self.end_headers();self.wfile.write(raw)
 def allowed(self):
  host=self.headers.get('Host','');valid={f'localhost:{self.server.server_port}',f'127.0.0.1:{self.server.server_port}'}
  origin=self.headers.get('Origin')
  return host in valid and (not origin or origin==f'http://{host}')
 def token(self):
  jar=SimpleCookie()
  try:jar.load(self.headers.get('Cookie',''));return jar[COOKIE].value if COOKIE in jar else ''
  except Exception:return ''
 def do_GET(self):
  if not self.allowed():return self.reply(403,{'error':'Host ou origem inválidos'})
  path=urlsplit(self.path).path
  if path=='/api/catalog':return self.reply(200,CATALOG.read_bytes())
  if path=='/api/health':return self.reply(200,{'status':'ok','mode':'local_demo'})
  if path=='/api/state':
   try:
    with connect(self.server.db_path) as db:return self.reply(200,state(db,identity(db,self.token())))
   except PermissionError as e:return self.reply(401,{'error':str(e)})
  if path.startswith('/produto/') or path in ['/','/acesso','/planner','/blog']:name='index.html'
  elif path in ['/app.js','/style.css']:name=path[1:]
  else:return self.reply(404,{'error':'Não encontrado'})
  mime={'index.html':'text/html','app.js':'text/javascript','style.css':'text/css'}[name]
  return self.reply(200,(STATIC/name).read_bytes(),mime+'; charset=utf-8')
 def do_POST(self):
  if not self.allowed():return self.reply(403,{'error':'Host ou origem inválidos'})
  try:
   length=int(self.headers.get('Content-Length','0'))
   if not 0<length<=16384:raise ValueError('Corpo inválido')
   data=json.loads(self.rfile.read(length))
   if not isinstance(data,dict):raise ValueError('JSON inválido')
   path=urlsplit(self.path).path
   if path=='/api/redeem':
    session=redeem(self.server.db_path,data.get('token'))
    return self.reply(200,{'ok':True},cookie=f'{COOKIE}={session}; HttpOnly; SameSite=Strict; Path=/; Max-Age={SESSION_TTL}')
   with connect(self.server.db_path) as db:
    owner=identity(db,self.token())
    if path=='/api/day':
     day=data.get('day');done=data.get('done')
     if type(day) is not int or not 1<=day<=21 or type(done) is not bool:raise ValueError('Dia inválido')
     db.execute('INSERT INTO day_entry VALUES(?,?,?,?,?) ON CONFLICT(entitlement_id,day) DO UPDATE SET priority=excluded.priority,note=excluded.note,done=excluded.done',(owner,day,text(data,'priority',300),text(data,'note',3000),int(done)))
    elif path=='/api/preferences':
     minutes=data.get('minutes');start=text(data,'start_date',10)
     if minutes not in [5,10,15,20,30] or type(minutes) is not int:raise ValueError('Tempo inválido')
     if start:date.fromisoformat(start)
     db.execute('INSERT INTO preferences VALUES(?,?,?,?) ON CONFLICT(entitlement_id) DO UPDATE SET goal=excluded.goal,minutes=excluded.minutes,start_date=excluded.start_date',(owner,text(data,'goal',300),minutes,start))
    elif path=='/api/logout':
     db.execute('DELETE FROM session WHERE hash=?',(digest(self.token()),));db.commit()
     return self.reply(200,{'ok':True},cookie=f'{COOKIE}=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0')
    else:return self.reply(404,{'error':'Não encontrado'})
    db.commit();return self.reply(200,state(db,owner))
  except PermissionError as e:return self.reply(401,{'error':str(e)})
  except (ValueError,TypeError,sqlite3.IntegrityError):return self.reply(400,{'error':'Confira os dados informados'})

def serve(path,port=8001):
 init(path);server=ThreadingHTTPServer(('127.0.0.1',port),Handler);server.db_path=str(path);return server

def main():
 p=argparse.ArgumentParser();p.add_argument('action',choices=['serve','grant','revoke'],nargs='?',default='serve');p.add_argument('--db',default='.data/factory.sqlite3');p.add_argument('--port',type=int,default=8001);p.add_argument('--buyer');a=p.parse_args();init(a.db)
 if a.action=='grant':
  if not a.buyer:p.error('--buyer obrigatório')
  print(f'http://127.0.0.1:{a.port}/acesso#token={issue_link(a.db,a.buyer)}')
 elif a.action=='revoke':
  if not a.buyer:p.error('--buyer obrigatório')
  with connect(a.db) as db:db.execute('UPDATE entitlement SET active=0 WHERE buyer=?',(a.buyer.strip().lower(),))
  print('Acesso revogado, incluindo sessões já abertas.')
 else:
  server=serve(a.db,a.port);print(f'Factory local: http://127.0.0.1:{server.server_port}',flush=True);server.serve_forever()
if __name__=='__main__':main()
