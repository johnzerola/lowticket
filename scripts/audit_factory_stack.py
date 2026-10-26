"""Audita documentação fixada; não executa código remoto nem instala dependências."""
import concurrent.futures,json,subprocess,urllib.request
from datetime import datetime,timezone
from pathlib import Path
REPOS=['microsoft/playwright-mcp','browser-use/browser-harness','Hiberius/competitor-ad-intelligence','Synero/meta-ads-analyzer','facebook/facebook-python-business-sdk','gntrs/swipefile','coreyhaines31/marketingskills','sergebulaev/instagram-skills','AutomateLab-tech/publishing-skills','blader/humanizer','withastro/astro','supabase/supabase','typst/typst','jgm/pandoc','heygen-com/hyperframes','gitroomhq/postiz-app','diegomura/react-pdf','better-auth/better-auth','remotion-dev/remotion']
P=Path('market_research/2026-10-21/factory_stack')
def audit(repo):
 d={'repository':repo,'observed_at':datetime.now(timezone.utc).isoformat(),'executed':False,'files':{}}
 try:
  r=subprocess.run(['git','ls-remote',f'https://github.com/{repo}.git','HEAD'],capture_output=True,text=True,timeout=30,check=True);sha=r.stdout.split()[0];d['commit']=sha
  for name in ['README.md','LICENSE','LICENSE.md','LICENSE.txt','COPYING','package.json','pyproject.toml','Cargo.toml']:
   if name in ['LICENSE.md','LICENSE.txt','COPYING'] and any('content' in d['files'].get(n,{}) for n in ['LICENSE','LICENSE.md','LICENSE.txt','COPYING']):continue
   url=f'https://raw.githubusercontent.com/{repo}/{sha}/{name}'
   try:
    with urllib.request.urlopen(url,timeout=15) as response:s=response.read(150000).decode('utf-8','replace')
    d['files'][name]={'url':url,'content':s}
   except Exception as e:d['files'][name]={'url':url,'error':str(e)}
 except Exception as e:d['error']=str(e)[:200]
 return d
if __name__=='__main__':
 P.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:r=list(ex.map(audit,REPOS))
 (P/'repository_audit.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
 for d in r:print(d['repository'],d.get('commit',d.get('error')),[(n,len(f['content'])) for n,f in d['files'].items() if 'content' in f])
