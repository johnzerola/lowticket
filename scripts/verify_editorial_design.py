import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
import fitz
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'.data/artifacts/rotina21-editorial'
async def main():
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium');page=await browser.new_page(viewport={'width':1280,'height':1000},locale='pt-BR')
  await page.goto('http://127.0.0.1:8002/rotina21-editorial/rotina21-editorial.html',wait_until='networkidle');await page.evaluate('document.fonts.ready');assert await page.evaluate('document.fonts.check("16px Fraunces")');await page.pdf(path=str(out/'rotina21-editorial.pdf'),prefer_css_page_size=True,print_background=True)
  await page.goto('http://127.0.0.1:3100',wait_until='networkidle');await page.screenshot(path=str(out/'paperclip-overview.png'),full_page=True)
  await browser.close()
 pdf=fitz.open(out/'rotina21-editorial.pdf');assert len(pdf)>=6
 for i in [0,1,3]:
  pix=pdf[i].get_pixmap(matrix=fitz.Matrix(1.5,1.5));pix.save(out/f'editorial-page-{i+1}.png')
 report={'pages':len(pdf),'font_loaded':True,'text_selectable':all(bool(p.get_text().strip()) for p in pdf),'blank_pages':sum(not p.get_text().strip() for p in pdf),'pdf_bytes':(out/'rotina21-editorial.pdf').stat().st_size,'scope':'Same sample manuscript, new layout; not final product'}
 (ROOT/'market_research/2026-10-21/design_orchestration/editorial_verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
asyncio.run(main())
