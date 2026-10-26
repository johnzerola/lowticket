"""Rodada limitada de consultas públicas usando Playwright MCP oficial.
Não usa endpoints privados, login, stealth, rotação de proxy ou download de mídia.
"""
import asyncio,hashlib,json,os
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlencode
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from scripts.research_meta_mcp import value,texts
from scripts.meta_ad_observations import parse_ads

QUERIES={
 'BR':('pt-BR',['filhote ebook','planner familiar','perguntas para casais','rotina visual','devocional casal']),
 'US':('en-US',['new puppy guide','family planner','couples journal','visual routine','couples devotional']),
 'MX':('es-MX',['organizador familiar','preguntas para parejas','rutina visual','devocional parejas']),
 'ES':('es-ES',['organizador familiar','preguntas para parejas','rutina visual','devocional parejas'])}
FOLDER=Path('market_research/2026-10-21/browser_ads_audit')

async def main(queries=None,output_name="market_queries.json",raw_prefix=""):
    queries=queries or QUERIES
    private=Path('.data/meta-market-research');private.mkdir(parents=True,exist_ok=True)
    results=[]
    env=dict(os.environ)
    proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    if proxy:
        env['PLAYWRIGHT_MCP_PROXY_SERVER']=proxy
        env['PLAYWRIGHT_MCP_PROXY_BYPASS']='127.0.0.1,localhost'
    cli=Path('.data/tools/playwright-mcp/node_modules/@playwright/mcp/cli.js').resolve()
    params=StdioServerParameters(command='node',args=[str(cli),'--headless','--isolated','--executable-path','/usr/bin/chromium','--no-webmcp','--timeout-navigation','25000','--output-dir',str(Path('.data/mcp-markets').resolve())],env=env)
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as client:
            await client.initialize()
            stop=False
            for country,(language,terms) in queries.items():
                if stop:break
                for term in terms:
                    url='https://www.facebook.com/ads/library/?'+urlencode({'active_status':'active','ad_type':'all','country':country,'q':term,'search_type':'keyword_unordered','media_type':'all'})
                    record={'country_requested':country,'query_language':language,'query':term,'url':url,'observed_at':datetime.now(timezone.utc).isoformat(),'ads':[]}
                    try:
                        await client.call_tool('browser_navigate',{'url':url})
                        await client.call_tool('browser_wait_for',{'time':3})
                        status=await client.call_tool('browser_evaluate',{'function':"() => ({http_status:performance.getEntriesByType('navigation')[0]?.responseStatus || null,country_visible:document.querySelector('[role=combobox]')?.innerText || null,text:document.body.innerText})"})
                        data=value(status)
                        if data.get('http_status')==200 and 'Library ID:' not in data.get('text',''):
                            submitted=await client.call_tool('browser_type',{'target':'input[type=search]','text':term,'submit':True})
                            if submitted.isError:record['ui_error']=texts(submitted)[:400]
                            else:
                                await client.call_tool('browser_wait_for',{'time':4})
                                status=await client.call_tool('browser_evaluate',{'function':"() => ({http_status:performance.getEntriesByType('navigation')[0]?.responseStatus || null,country_visible:document.querySelector('[role=combobox]')?.innerText || null,text:document.body.innerText})"})
                                data=value(status)
                        text=data.pop('text','')
                        record.update({k:v for k,v in data.items() if k!='unparsed'})
                        if 'unparsed' in data:record['error']=data['unparsed'][:400]
                        if text:
                            raw=private/f'{raw_prefix}{len(results):02d}-{country}.txt';raw.write_text(text,encoding='utf-8')
                            record['source_text_sha256']=hashlib.sha256(text.encode()).hexdigest()
                            record['ads']=parse_ads(text,record['observed_at'],country,term)
                            record['visible_text_length']=len(text)
                        record['limitation']='Primeiros cards carregados, sem paginação ou coleta exaustiva. Resultados amplos podem ser irrelevantes. Totais e idade não indicam lucro.'
                    except Exception as error:record['error']=str(error).split('\n')[0][:400]
                    results.append(record)
                    (FOLDER/output_name).write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
                    print(country,term,record.get('http_status'),'cards:',len(record['ads']),record.get('error',''),flush=True)
                    if record.get('http_status') in (403,429):
                        record['stopped_for_country']=True
                        if record.get('http_status')==429:stop=True
                        break
            await client.call_tool('browser_close',{})
if __name__=='__main__':asyncio.run(main())
