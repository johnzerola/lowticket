"""Browser checks for the installed local hub, Swipefile demo and native n8n."""
import asyncio
import json
from pathlib import Path
from urllib.parse import urlsplit
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.data/qa/requested-stack'

async def main():
    OUT.mkdir(parents=True,exist_ok=True);result={};errors=[];blocked=set()
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
        context=await browser.new_context(viewport={'width':1440,'height':1000},locale='pt-BR')
        async def local_only(route):
            url=route.request.url;host=urlsplit(url).hostname
            if url.startswith(('data:','blob:')) or host in ('127.0.0.1','localhost'):await route.continue_()
            else:blocked.add(host or 'unknown');await route.abort()
        await context.route('**/*',local_only)
        page=await context.new_page();page.on('pageerror',lambda err:errors.append(str(err)))
        await page.goto('http://127.0.0.1:8300',wait_until='networkidle')
        assert await page.locator('tbody tr').count()==21
        assert 'licença pendente' in await page.locator('tbody').inner_text()
        await page.screenshot(path=str(OUT/'hub-desktop.png'),full_page=True);result['hub_21_sources']=True
        await page.get_by_role('link',name='Instalação e limites').click();assert 'Serviços preparados' in await page.locator('body').inner_text();result['setup_document_accessible']=True
        await page.goto('http://127.0.0.1:8350',wait_until='networkidle')
        await page.get_by_text('demo',exact=False).first.wait_for(timeout=15000)
        assert len(await page.locator('body').inner_text())>300
        await page.screenshot(path=str(OUT/'swipefile-demo.png'),full_page=True);result['swipefile_demo_visible']=True
        cookies=json.loads((ROOT/'.data/stack/n8n-cookies.json').read_text())
        await context.add_cookies([{**cookie,'httpOnly':True,'secure':False,'sameSite':'Lax'} for cookie in cookies])
        response=await page.goto('http://127.0.0.1:8310/home/workflows',wait_until='domcontentloaded');assert response.status==200
        await page.wait_for_function('document.body.innerText.length>250',timeout=20000)
        assert '/signin' not in page.url and '/setup' not in page.url
        await page.get_by_text('BrandOS — Ler contexto de produto (manual)',exact=True).first.wait_for(timeout=20000)
        await page.screenshot(path=str(OUT/'n8n-local-owner.png'),full_page=True);result['n8n_authenticated_local_ui']=True;result['n8n_manual_workflow_visible']=True
        await page.set_viewport_size({'width':390,'height':844});await page.goto('http://127.0.0.1:8300',wait_until='networkidle')
        assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth');await page.screenshot(path=str(OUT/'hub-mobile.png'),full_page=True);result['hub_mobile_no_horizontal_overflow']=True
        result['browser_errors']=errors;result['external_hosts_blocked_in_test']=sorted(blocked)
        await browser.close()
    # Third-party app errors are recorded separately; the hub contracts remain explicit.
    (OUT/'browser-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':asyncio.run(main())
