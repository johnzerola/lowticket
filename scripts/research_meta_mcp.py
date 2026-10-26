"""Teste real do MCP oficial e consultas públicas por mercado.
Sem login, stealth, resolução de CAPTCHA, rotação de proxy ou alteração de TLS.
"""
import asyncio,json,os,re,threading
from datetime import datetime,timezone
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
from urllib.parse import urlencode
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from scripts.meta_ad_observations import parse_ads

FOLDER=Path('market_research/2026-10-21/browser_ads_audit')
MARKETS=[('BR','pt-BR','planner filhote'),('US','en-US','puppy training ebook'),('MX','es-MX','guía cachorro'),('ES','es-ES','guía cachorro')]

class Fixture(BaseHTTPRequestHandler):
 def do_GET(self):
  data=b'<!doctype html><html lang="pt-BR"><title>BrandOS MCP smoke</title><input aria-label="Pesquisa" id="q"><button id="go" onclick="document.getElementById(\'status\').textContent=\'Consulta preparada: \'+document.getElementById(\'q\').value">Preparar</button><p id="status">Aguardando</p></html>'
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(data)
 def log_message(self,*args):pass

def texts(result):return '\n'.join(x.text for x in result.content if hasattr(x,'text'))
def value(result):
 text=texts(result)
 match=re.search(r'### Result\s*\n(.*?)(?=\n### |\Z)',text,re.S)
 try:return json.loads(match[1]) if match else {'unparsed':text[:2000]}
 except Exception:return {'unparsed':text[:2000]}

async def main():
 FOLDER.mkdir(parents=True,exist_ok=True)
 cli=Path('.data/tools/playwright-mcp/node_modules/@playwright/mcp/cli.js').resolve()
 if not cli.exists():raise RuntimeError('Instale a versão fixada @playwright/mcp@0.0.83 primeiro.')
 server=HTTPServer(('127.0.0.1',0),Fixture)
 thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 env=dict(os.environ)
 proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
 if proxy:
  env['PLAYWRIGHT_MCP_PROXY_SERVER']=proxy
  env['PLAYWRIGHT_MCP_PROXY_BYPASS']='127.0.0.1,localhost'
 args=[str(cli),'--headless','--isolated','--executable-path','/usr/bin/chromium','--proxy-bypass','127.0.0.1,localhost','--no-webmcp','--timeout-navigation','25000','--output-dir',str(Path('.data/mcp').resolve())]
 record={'package':'@playwright/mcp','version':'0.0.83','checked_at':datetime.now(timezone.utc).isoformat(),'tls_verification':True,'profile':'isolado, sem sessão pessoal','markets':[]}
 try:
  async with stdio_client(StdioServerParameters(command='node',args=args,env=env)) as (read,write):
   async with ClientSession(read,write) as client:
    await client.initialize()
    available=await client.list_tools();record['tools']=[x.name for x in available.tools]
    (FOLDER/'mcp_tool_schemas.json').write_text(json.dumps({x.name:x.inputSchema for x in available.tools},indent=2),encoding='utf-8')
    nav=await client.call_tool('browser_navigate',{'url':f'http://127.0.0.1:{server.server_port}/'})
    if nav.isError:raise RuntimeError(texts(nav)[:500])
    navtext=texts(nav)
    record['smoke_navigation']=navtext[:4000]
    textbox=re.search(r'textbox \"Pesquisa\" \[ref=([^\]]+)\]',navtext)
    button=re.search(r'button \"Preparar\" \[ref=([^\]]+)\]',navtext)
    typed=await client.call_tool('browser_type',{'target':textbox[1] if textbox else '#q','text':'filhotes'})
    clicked=await client.call_tool('browser_click',{'target':button[1] if button else '#go'})
    record['smoke_type_result']=texts(typed)[:2500]
    record['smoke_click_result']=texts(clicked)[:2500]
    if typed.isError or clicked.isError:raise RuntimeError('MCP recusou interação na página local de teste.')
    smoke=await client.call_tool('browser_evaluate',{'function':"() => ({status:document.getElementById('status').textContent})"})
    record['control_smoke']=value(smoke)
    record['control_smoke_passed']=record['control_smoke'].get('status')=='Consulta preparada: filhotes'
    if not record['control_smoke_passed']:raise RuntimeError('Teste funcional MCP não confirmou a interação.')
    print('MCP inicializado; navegação, digitação e clique confirmados.',flush=True)
    for country,language,term in MARKETS:
     url='https://www.facebook.com/ads/library/?'+urlencode({'active_status':'active','ad_type':'all','country':country,'q':term,'search_type':'keyword_unordered','media_type':'all'})
     item={'country_requested':country,'query_language':language,'query':term,'url':url,'checked_at':datetime.now(timezone.utc).isoformat()}
     try:
      navigated=await client.call_tool('browser_navigate',{'url':url})
      await client.call_tool('browser_wait_for',{'time':3})
      response=await client.call_tool('browser_evaluate',{'function':"() => { const nav=performance.getEntriesByType('navigation')[0]; return {http_status:nav?.responseStatus || null, title:document.title, excerpt:document.body.innerText.slice(0,5000), failed_resources:performance.getEntriesByType('resource').filter(e=>e.responseStatus>=400).map(e=>({origin:new URL(e.name).origin,type:e.initiatorType,status:e.responseStatus}))}; }"})
      item.update(value(response));item['tool_error']=bool(response.isError)
      if item.get('http_status')==200 and not re.search(r'Library ID:|ID da biblioteca:|Identificador de la biblioteca:',item.get('excerpt','')):
       submitted=await client.call_tool('browser_type',{'target':'input[type=search]','text':term,'submit':True})
       item['ui_search_error']=texts(submitted)[:800] if submitted.isError else None
       if not submitted.isError:
        await client.call_tool('browser_wait_for',{'time':4})
        refreshed=await client.call_tool('browser_evaluate',{'function':"() => ({title:document.title,excerpt:document.body.innerText.slice(0,6000)})"})
        item.update(value(refreshed))
      raw=item.pop('excerpt','')
      private=Path('.data/meta-market-research');private.mkdir(parents=True,exist_ok=True)
      (private/f'primary-{country}.txt').write_text(raw,encoding='utf-8')
      item['ads_confirmed']=parse_ads(raw,item['checked_at'],country,term)
      item['limitation']='Uma resposta bloqueada ou sem cards não representa ausência de anúncios, demanda ou lucro. Idioma da consulta não confirma idioma dos anúncios. Nenhum ROI de concorrente foi inferido.'
     except Exception as e:item['error']=str(e).split('\n')[0][:400]
     record['markets'].append(item)
     (FOLDER/'mcp_meta_results.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
     print(country,language,item.get('http_status'),item.get('title'),item.get('error') or item.get('unparsed','')[:180],flush=True)
     if item.get('http_status')==429:
      record['stopped_due_to_rate_limit']=True;break
    await client.call_tool('browser_close',{})
 finally:
  server.shutdown();server.server_close();thread.join()
  (FOLDER/'mcp_meta_results.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':asyncio.run(main())
