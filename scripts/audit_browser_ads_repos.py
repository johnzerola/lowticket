"""Auditoria documental de ferramentas; não executa código dos repositórios."""
import concurrent.futures,json,subprocess,urllib.request
from datetime import datetime,timezone
from pathlib import Path

REPOS=['browser-use/browser-use','browser-use/browser-harness','microsoft/playwright-mcp','ChromeDevTools/chrome-devtools-mcp','BrowserMCP/mcp','hangwin/mcp-chrome','thenavidm/facebook-ad-library-mcp-cli','proxy-intell/facebook-ads-library-mcp','RamsesAguirre777/facebook-ads-library-mcp','pipeboard-co/meta-ads-mcp','Hiberius/competitor-ad-intelligence','kalilfagundes/meta-ads-competitor-tracker','gntrs/swipefile','mdaywick/meta-ads-analyzer','Synero/meta-ads-analyzer','facebook/facebook-python-business-sdk','codegobrrrr9/metads-handbrake','ezra-anchovy/ad-longevity-tracker','fly0pants/awesome-ad-intelligence']
FILES=['README.md','LICENSE','package.json','pyproject.toml']
def audit(repo):
 r={'repository':repo,'checked_at':datetime.now(timezone.utc).isoformat(),'executed':False,'files':{}}
 try:
  proc=subprocess.run(['git','ls-remote',f'https://github.com/{repo}.git','HEAD'],capture_output=True,text=True,timeout=25)
  if proc.returncode or not proc.stdout.strip():return dict(r,error='Não foi possível resolver HEAD com acesso Git existente.')
  sha=proc.stdout.split()[0];r['commit']=sha
  for filename in FILES:
   url=f'https://raw.githubusercontent.com/{repo}/{sha}/{filename}'
   try:
    with urllib.request.urlopen(url,timeout=20) as response:r['files'][filename]={'url':url,'content':response.read(120000).decode('utf-8','replace')}
   except Exception as e:r['files'][filename]={'url':url,'error':str(e)}
 except Exception as e:r['error']=str(e)
 return r
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as p:results=list(p.map(audit,REPOS))
 folder=Path('market_research/2026-10-21/browser_ads_audit');folder.mkdir(parents=True,exist_ok=True)
 (folder/'repository_documents.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
 for r in results:print(r['repository'],r.get('commit',r.get('error')),[(k,'ok' if 'content' in v else 'não obtido') for k,v in r['files'].items()])
