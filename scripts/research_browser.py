"""Inspeção de interfaces públicas com Chromium, sem login, stealth ou contorno.
Usa a confiança TLS normal. Não compra, publica nem envia formulários.
Textos ficam em .data; relatório inclui somente metadados de acesso.
"""
import asyncio
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from playwright.async_api import async_playwright

TARGETS={
 'checkout_shiba':'https://pay.hotmart.com/Q99597652Y',
 'meta_filhote':'https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=BR&q=filhote&search_type=keyword_unordered',
 'tiktok_top_ads':'https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en',
 'trends_brasil':'https://trends.google.com/trends/explore?geo=BR&hl=pt-BR&q=filhote,rotina%20visual,organiza%C3%A7%C3%A3o%20familiar',
 'reclame_aqui':'https://www.reclameaqui.com.br/busca/?q=Guia%20Shiba%20Inu',
}

async def main():
 output=Path('market_research/2026-10-21/browser_access.json')
 private=Path('.data/browser');private.mkdir(parents=True,exist_ok=True)
 results=[]
 async with async_playwright() as p:
  options={'executable_path':'/usr/bin/chromium','headless':True,'timeout':30000}
  proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
  if proxy:options['proxy']={'server':proxy}
  browser=await p.chromium.launch(**options)
  try:
   context=await browser.new_context(locale='pt-BR',viewport={'width':1440,'height':1000})
   for name,url in TARGETS.items():
    record={'source':name,'url':url,'checked_at':datetime.now(timezone.utc).isoformat(),'tls_verification':True,'authenticated':False}
    page=await context.new_page()
    failed=set()
    page.on('requestfailed',lambda request, failures=failed: failures.add(urlsplit(request.url).hostname))
    try:
     response=await page.goto(url,wait_until='domcontentloaded',timeout=25000)
     await page.wait_for_timeout(3000)
     text=await page.locator('body').inner_text(timeout=5000)
     (private/f'{name}.txt').write_text(re.sub(r'CKTID-[A-Za-z0-9-]+','[código de sessão omitido]',text),encoding='utf-8')
     await page.screenshot(path=str(private/f'{name}.png'),timeout=8000)
     record.update(http_status=response.status if response else None,title=await page.title(),visible_text_length=len(text),failed_hosts=sorted(x for x in failed if x))
     print(name,record['http_status'],record['title'],text[:180].replace('\n',' '),flush=True)
     if name=='checkout_shiba':
      (private/'checkout_buttons.json').write_text(json.dumps([t for t in await page.get_by_role('button').all_text_contents() if 'country' in t.lower()],ensure_ascii=False),encoding='utf-8')
    except Exception as e:
     record['error']=str(e).split('\n')[0]
     print(name,record['error'],flush=True)
    finally:
     results.append(record)
     output.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
     await page.close()
  finally:await browser.close()
if __name__=='__main__':asyncio.run(main())
