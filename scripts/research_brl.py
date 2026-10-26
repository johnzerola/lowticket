"""Consulta cotações públicas após selecionar Brasil; não preenche nem compra.
Registra preço à vista apenas quando esse contexto estiver explicitamente visível.
"""
import asyncio,json,os,re
from datetime import datetime,timezone
from pathlib import Path
from playwright.async_api import async_playwright

MONEY=r'R\$\s*([\d.]+,\d{2})'
def money(value):return float(value.replace('.','').replace(',','.'))
def parse_fragments(text):
    compact=' '.join(text.split())
    cash=re.search(MONEY+r'\s*(?:à vista|a vista)',compact,re.I)
    installments=re.search(r'(\d+)\s*x\s*de\s*'+MONEY,compact,re.I)
    total=re.search(r'Total\s+de\s*'+MONEY,compact,re.I)
    result={'cash_price_brl':money(cash[1]) if cash else None,'cash_quote':cash[0] if cash else None,'installment_count':None,'installment_brl':None,'default_payment_total_brl':money(total[1]) if total else None}
    if installments:result.update(installment_count=int(installments[1]),installment_brl=money(installments[2]))
    return result

async def main():
    folder=Path('market_research/2026-10-21')
    offers=json.loads((folder/'checkout_prices.json').read_text())
    results=[]
    async with async_playwright() as p:
        opts={'executable_path':'/usr/bin/chromium','headless':True,'timeout':30000}
        proxy=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        if proxy:opts['proxy']={'server':proxy}
        b=await p.chromium.launch(**opts)
        try:
            context=await b.new_context(locale='pt-BR',viewport={'width':1280,'height':1000})
            for offer in offers:
                record={k:offer[k] for k in ['title','hypothesis','offer_url','checkout_url']}
                record.update(checked_at=datetime.now(timezone.utc).isoformat(),tls_verification=True,operation='Seleção pública de país Brasil, sem identificação nem compra')
                page=await context.new_page()
                try:
                    response=await page.goto(offer['checkout_url'],wait_until='domcontentloaded',timeout=25000)
                    record['http_status']=response.status
                    if response.status>=400:
                        record['error']='Acesso recusado; não contornado.'
                        continue
                    try:await page.wait_for_load_state('networkidle',timeout=7000)
                    except Exception:pass
                    button=page.get_by_role('button',name=re.compile(r'Change country|Alterar país'))
                    label=await button.inner_text(timeout=5000)
                    if '🇧🇷' not in label:
                        await button.click()
                        await page.get_by_text('Brazil',exact=True).click(timeout=5000)
                    await page.wait_for_function("Array.from(document.querySelectorAll('button')).some(b=>b.innerText.includes('🇧🇷') && b.innerText.includes('país'))",timeout=10000)
                    await page.wait_for_timeout(1200)
                    label=await page.get_by_role('button',name=re.compile('Alterar país')).inner_text()
                    text=await page.locator('body').inner_text()
                    fragments=[line.strip() for line in text.splitlines() if re.search(r'R\$|à vista',line,re.I)]
                    record.update(selected_country='BR',country_label=label,displayed_price=await page.locator('[data-testid="product-price"]').inner_text(),price_fragments=fragments,**parse_fragments(' '.join(fragments)))
                    single=re.fullmatch(MONEY,record['displayed_price'].strip())
                    record['single_displayed_price_brl']=money(single[1]) if single else None
                    record['limitation']='Cotação pública após selecionar Brasil; condições e impostos finais podem depender do comprador. Não é compra nem teste de entrega. Valor à vista só registrado quando explícito.'
                    Path('.data/browser').mkdir(parents=True,exist_ok=True)
                    await page.screenshot(path=f'.data/browser/brl-{len(results)}.png')
                except Exception as error:record['error']=str(error).split('\n')[0]
                finally:
                    await page.close();results.append(record)
                    (folder/'brl_prices.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
                    print(record['title'],'à vista:',record.get('cash_price_brl'),'parcelas:',record.get('displayed_price'),record.get('error',''),flush=True)
                if record.get('http_status')==429:break
        finally:await b.close()
if __name__=='__main__':asyncio.run(main())
