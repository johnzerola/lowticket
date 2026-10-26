"""Verificação real do site, planner e exportações; só dados sintéticos locais."""
import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
from factory.app import issue_link
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.data/artifacts/factory';OUT.mkdir(parents=True,exist_ok=True)
async def main():
 results={}
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium')
  context=await browser.new_context(viewport={'width':1440,'height':1050},locale='pt-BR');page=await context.new_page()
  await page.goto('http://127.0.0.1:4321/',wait_until='networkidle');results['storefront_cards']=await page.locator('article.card').count();assert results['storefront_cards']==5
  await page.screenshot(path=str(OUT/'01-storefront-desktop.png'),full_page=True)
  await page.goto('http://127.0.0.1:4321/blog/retomar-rotina/',wait_until='networkidle');assert await page.locator('article h2').count()==3;results['blog_static_text']=True
  mobile=await browser.new_context(viewport={'width':390,'height':844},is_mobile=True,device_scale_factor=1);mp=await mobile.new_page();await mp.goto('http://127.0.0.1:4321/produto/rotina21/',wait_until='networkidle')
  results['mobile_no_horizontal_overflow']=await mp.evaluate('document.documentElement.scrollWidth<=innerWidth');assert results['mobile_no_horizontal_overflow'];await mp.screenshot(path=str(OUT/'02-product-mobile.png'),full_page=True)
  token=issue_link(ROOT/'.data/factory.sqlite3','browser-alice@example.test');await page.goto('http://127.0.0.1:8001/acesso#token='+token);await page.get_by_role('button',name='Abrir meu planner').click();await page.wait_for_url('**/planner');await page.locator('#goal').fill('Organizar uma prioridade por dia');await page.locator('#minutes').select_option('15');await page.get_by_role('button',name='Salvar meu plano',exact=True).click();await page.get_by_role('status').filter(has_text='Seu plano foi salvo.').wait_for()
  await page.locator('#priority').fill('Separar os materiais de amanhã');await page.locator('#note').fill('Registro sintético usado apenas na verificação do protótipo.');await page.locator('#done').check();await page.get_by_role('button',name='Salvar este dia',exact=True).click();await page.get_by_role('status').filter(has_text='Dia salvo.').wait_for();await page.reload();assert await page.locator('#priority').input_value()=='Separar os materiais de amanhã';assert await page.locator('#done').is_checked();results['planner_persistence']=True;await page.screenshot(path=str(OUT/'03-planner-desktop.png'),full_page=True)
  await mp.goto('http://127.0.0.1:8001/acesso#token='+issue_link(ROOT/'.data/factory.sqlite3','browser-bob@example.test'));await mp.get_by_role('button',name='Abrir meu planner').click();await mp.wait_for_url('**/planner');assert await mp.locator('#priority').input_value()=='';results['buyer_isolation_browser']=True
  await page.goto('http://127.0.0.1:8002/factory/rotina21-carousel.html');await page.set_viewport_size({'width':1080,'height':1080});await page.screenshot(path=str(OUT/'04-carousel-first-slide.png'));results['carousel_preview']=True
  await page.goto('http://127.0.0.1:8002/rotina21/rotina21-amostra.html');await page.add_style_tag(content='body{font:11pt/1.5 sans-serif;color:#193c33}h1,h2{page-break-after:avoid}a{color:#17664e}');await page.pdf(path=str(ROOT/'.data/artifacts/rotina21/rotina21-amostra.pdf'),format='A4',margin={'top':'18mm','bottom':'18mm','left':'20mm','right':'20mm'},print_background=True);results['pdf_bytes']=(ROOT/'.data/artifacts/rotina21/rotina21-amostra.pdf').stat().st_size;assert results['pdf_bytes']>10000
  await browser.close()
 (OUT/'browser-verification.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
if __name__=='__main__':asyncio.run(main())
