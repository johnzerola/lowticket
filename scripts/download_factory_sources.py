"""Baixa árvores completas por commit, sem executar código ou alterar ambiente global."""
import argparse,concurrent.futures,hashlib,json,tarfile,tempfile,urllib.request
from datetime import datetime,timezone
from pathlib import Path
AUDIT=Path('market_research/2026-10-21/factory_stack/repository_audit.json')
ROOT=Path('.data/vendor')
EXCLUDED={'remotion-dev/remotion','diegomura/react-pdf','better-auth/better-auth','supabase/supabase'}
def download(row):
 repo,sha=row['repository'],row['commit'];name=repo.replace('/','--');dest=ROOT/(name+'-'+sha);archive=ROOT/(name+'-'+sha+'.tar.gz');marker=dest/'.brandos-source.json'
 if marker.exists():return json.loads(marker.read_text())
 url=f'https://codeload.github.com/{repo}/tar.gz/{sha}';record={'repository':repo,'commit':sha,'archive_url':url,'source_path':str(dest),'archive_path':str(archive),'dependencies_installed':False,'executed':False}
 try:
  digest=hashlib.sha256();size=0
  with urllib.request.urlopen(url,timeout=90) as r,archive.open('wb') as target:
   while block:=r.read(1024*1024):
    size+=len(block)
    if size>250*1024*1024:raise ValueError('Limite de 250MiB por snapshot')
    digest.update(block);target.write(block)
  with tarfile.open(archive,'r:gz') as tar:
   members=tar.getmembers()
   if len(members)>100000 or sum(m.size for m in members)>2*1024**3:raise ValueError('Árvore excede limite')
   top=members[0].name.split('/')[0];inert=[]
   def safe_filter(member,target):
    try:return tarfile.data_filter(member,target)
    except (tarfile.AbsoluteLinkError,tarfile.LinkOutsideDestinationError) as error:
     inert.append({'path':member.name,'link_target':member.linkname,'reason':str(error)});return None
   with tempfile.TemporaryDirectory(prefix=name+'-extract-',dir=ROOT) as temporary:
    temp=Path(temporary);tar.extractall(temp,filter=safe_filter);(temp/top).rename(dest)
   if inert:
    (dest/'.brandos-inert-links.json').write_text(json.dumps(inert,indent=2));record['inert_links']=inert
    record['extraction_note']='Original archive preserved; absolute/escaping links not activated and recorded separately.'
  record.update(archive_sha256=digest.hexdigest(),archive_bytes=size,file_count=sum(1 for x in dest.rglob('*') if x.is_file()),downloaded_at=datetime.now(timezone.utc).isoformat(),status='downloaded')
  marker.write_text(json.dumps(record,indent=2))
 except Exception as e:record.update(status='failed',error=str(e)[:300])
 print(repo,record['status'],record.get('archive_bytes'),flush=True);return record
if __name__=='__main__':
 ROOT.mkdir(parents=True,exist_ok=True)
 rows=[r for r in json.loads(AUDIT.read_text()) if r['repository'] not in EXCLUDED and r.get('commit')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:r=list(pool.map(download,rows))
 Path('tooling/factory-sources.lock.json').write_text(json.dumps({'schema_version':1,'note':'Árvore integral do commit, sem histórico git nem dependências externas/submódulos. Código remoto não executado.','sources':r},ensure_ascii=False,indent=2))
 if any(x['status']!='downloaded' for x in r):raise SystemExit(1)
