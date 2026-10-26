"""Inspeção da aba pública de reclamações, sem autores, contatos ou login."""
import asyncio,json,os
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlencode,urlsplit
from playwright.async_api import async_playwright

async def main():
 results=[]
 async with async_playwright() as p:
  opts={'executable_path':'/usr/bin/chromium','headless':True,'timeout':30000}
  proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
  if proxy:opts['proxy']={'server':proxy}
  b=await p.chromium.launch(**opts)
  try:
   context=await b.new_context(locale='pt-BR')
   for term in ['Guia Shiba Inu','ebook filhote']:
    url='https://www.reclameaqui.com.br/busca/?'+urlencode({'q':term})
    record={'query':term,'url':url,'checked_at':datetime.now(timezone.utc).isoformat(),'tls_verification':True,'complaint_links':[]}
    page=await context.new_page()
    try:
     response=await page.goto(url,wait_until='domcontentloaded',timeout=25000)
     record['http_status']=response.status
     if response.status>=400:
      record['limitation']='Acesso recusado; não contornado.'
      continue
     try:await page.wait_for_load_state('networkidle',timeout=7000)
     except Exception:pass
     reject=page.get_by_role('button',name='Rejeitar',exact=True)
     if await reject.count() and await reject.is_visible():await reject.click()
     tab=page.get_by_text('Reclamações',exact=True)
     for element in await tab.all():
      if await element.is_visible():
       await element.click();break
     await page.wait_for_timeout(2000)
     links=await page.locator('a[href]').evaluate_all('(els)=>els.filter(e=>e.offsetWidth && e.offsetHeight).map(e=>({url:e.href,title:e.innerText.trim()}))')
     for item in links:
      parsed=urlsplit(item['url']);parts=[p for p in parsed.path.split('/') if p]
      if parsed.hostname=='www.reclameaqui.com.br' and len(parts)>=2 and len(item['title'])>35 and parts[0] not in ['empresa','busca','cadastro','login','como-funciona']:
       record['complaint_links'].append({'url':item['url'],'title':item['title'][:350]})
     record['ui_interaction_verified']=bool(record['complaint_links'])
     record['limitation']='Lista vazia pode significar interação/renderização não concluída, nunca ausência de reclamações. Resultados de busca não são atribuídos automaticamente às ofertas Hotmart; título é alegação pública, não fato comprovado ou denominador de vendas.'
     Path('.data/browser').mkdir(parents=True,exist_ok=True)
     await page.screenshot(path=f'.data/browser/ra-{len(results)}.png')
    except Exception as e:record['error']=str(e).split('\n')[0]
    finally:
     results.append(record);await page.close()
     Path('market_research/2026-10-21/complaint_search.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
     print(term,record.get('http_status'),record.get('error'),record['complaint_links'],flush=True)
  finally:await b.close()
if __name__=='__main__':asyncio.run(main())
