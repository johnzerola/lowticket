"""Inspect updated local offer pages; no checkout or external accounts."""
import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
async def main():
 errors=[];slugs=["rotina21","rainha-da-casa","21-dias-com-deus","croche-do-zero","receitas-faceis"]
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(headless=True,executable_path="/usr/bin/chromium")
  page=await browser.new_page(viewport={"width":390,"height":844});page.on("pageerror",lambda e:errors.append(str(e)))
  for slug in slugs:
   await page.goto("http://127.0.0.1:8092/produto/"+slug+"/",wait_until="networkidle")
   assert await page.locator(".product-hero img").evaluate("e=>e.complete&&e.naturalWidth>0")
   assert await page.locator('meta[name="robots"]').get_attribute("content")=="noindex,nofollow"
   assert await page.evaluate("document.documentElement.scrollWidth<=innerWidth")
   assert "Venda ainda indisponível" in await page.locator("body").inner_text()
  await page.screenshot(path=str(ROOT/".data/qa/collection-v1/offer-mobile.png"),full_page=True)
  await browser.close()
 assert not errors,errors
 result={"offer_pages_checked":5,"covers_loaded":True,"mobile_no_horizontal_overflow":True,"noindex_preserved":True,"checkout_disabled":True,"browser_errors":errors}
 (ROOT/".data/qa/collection-v1/storefront-report.json").write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=="__main__":asyncio.run(main())
