"""Check conditional downsell math, missing inputs and the educational calculator UI."""
import asyncio
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.data/qa/us-low-ticket'

async def main(origin):
    OUT.mkdir(parents=True,exist_ok=True);result={};errors=[];external=[]
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
        page=await browser.new_page(viewport={'width':1440,'height':1000},locale='pt-BR')
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) and not r.url.startswith(origin+'/') else None)
        await page.goto(origin+'/calculadora.html')
        original=await page.evaluate("Object.fromEntries([...document.querySelectorAll('input')].map(x=>[x.id,Number(x.value)]))")
        model=await page.evaluate('(x)=>window.brandosOfferModel(x)',original)
        assert abs(model['gross']-52.34)<1e-9 and abs(model['parts']['downsell']-6.66)<1e-9
        assert abs(model['baseCpa']-18.6)<1e-9 and abs(model['funnelCpa']-30.872)<1e-9
        result['hypothetical_example_math']=True
        all_upsell=await page.evaluate('(x)=>window.brandosOfferModel({...x,upsellRate:100})',original)
        assert all_upsell['parts']['downsell']==0;result['downsell_excludes_upsell_buyers']=True
        only_base=await page.evaluate('(x)=>window.brandosOfferModel({...x,bumpRate:0,upsellRate:0,downsellRate:0})',original)
        assert only_base['gross']==original['base'] and only_base['baseCpa']==only_base['funnelCpa'];result['zero_extras_matches_base']=True
        all_downsell=await page.evaluate('(x)=>window.brandosOfferModel({...x,bumpRate:0,upsellRate:0,downsellRate:100})',original)
        assert all_downsell['gross']==original['base']+original['downsell'];result['conditional_downsell_denominator']=True
        await page.screenshot(path=str(OUT/'calculator-desktop.png'),full_page=True)
        await page.locator('#profit').fill('');assert await page.locator('#results').is_hidden();assert await page.locator('#error').is_visible();result['missing_input_not_assumed_zero']=True
        await page.locator('#reset').click();await page.locator('#costRate').fill('96');assert await page.locator('#results').is_hidden();result['invalid_cost_reserves_rejected']=True
        await page.locator('#reset').click();await page.locator('#profit').fill('1000');assert 'Sem margem' in await page.locator('#baseCpa').inner_text();result['negative_target_not_presented_as_budget']=True
        await page.locator('#reset').click();await page.set_viewport_size({'width':390,'height':844})
        assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth');await page.screenshot(path=str(OUT/'calculator-mobile.png'),full_page=True);result['mobile_no_horizontal_overflow']=True
        assert not external and not errors;result['external_requests']=external;result['browser_errors']=errors
        await browser.close()
    (OUT/'report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':
    handler=partial(SimpleHTTPRequestHandler,directory=str(ROOT/'.data/artifacts/us-low-ticket'))
    server=ThreadingHTTPServer(('127.0.0.1',0),handler)
    Thread(target=server.serve_forever,daemon=True).start()
    try:asyncio.run(main(f'http://127.0.0.1:{server.server_port}'))
    finally:server.shutdown();server.server_close()
