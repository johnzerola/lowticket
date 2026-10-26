"""Capture all PDF-page contact sheets as rendered HTML, plus representative app views."""
import argparse
import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.data/qa/collection-v1'
BASE='http://127.0.0.1:8090'
QA_BASE='http://127.0.0.1:8091'


async def main():
    shots=[]
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium')
        context=await browser.new_context(viewport={'width':1360,'height':1360},locale='pt-BR')
        page=await context.new_page()
        for source in sorted(OUT.glob('*/sheet-*.html')):
            await page.goto(QA_BASE+'/'+str(source.relative_to(OUT)),wait_until='networkidle')
            target=source.with_suffix('.png');await page.screenshot(path=str(target),full_page=True);shots.append(str(target.relative_to(ROOT)))
        await page.set_viewport_size({'width':1440,'height':1050})
        await page.goto(BASE+'/rainha-da-casa/',wait_until='networkidle');await page.locator('#chapters button').nth(2).click()
        await page.locator('#reader').scroll_into_view_if_needed();await page.screenshot(path=str(OUT/'reading-desktop-viewport.png'))
        mobile=await browser.new_context(viewport={'width':390,'height':844},is_mobile=True,locale='pt-BR')
        mp=await mobile.new_page();await mp.goto(BASE+'/receitas-faceis/',wait_until='networkidle');await mp.locator('#toolTab').click()
        await mp.locator('#tools').scroll_into_view_if_needed();await mp.screenshot(path=str(OUT/'recipes-mobile-viewport.png'))
        await browser.close()
    (OUT/'visual-review-index.json').write_text(json.dumps({'pdf_contact_sheets':shots},indent=2));print(json.dumps({'contact_sheets':len(shots),'pdf_pages':json.loads((OUT/'files-report.json').read_text())['pdf_pages_total']}))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base',default=BASE);parser.add_argument('--qa-base',default=QA_BASE);parser.add_argument('--out',type=Path,default=OUT)
    args=parser.parse_args();BASE=args.base;QA_BASE=args.qa_base;OUT=args.out.resolve()
    asyncio.run(main())
