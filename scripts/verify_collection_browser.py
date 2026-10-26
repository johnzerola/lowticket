"""Real browser checks for collection companions, with synthetic data only."""
import argparse
import asyncio
import json
import re
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.data/qa/collection-v1'
BASE='http://127.0.0.1:8090'
SLUGS=['rotina21','rainha-da-casa','21-dias-com-deus','croche-do-zero','receitas-faceis']


async def main():
    OUT.mkdir(parents=True,exist_ok=True);results={};errors=[]
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium')
        context=await browser.new_context(viewport={'width':1440,'height':1000},locale='pt-BR',accept_downloads=True)
        page=await context.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto(BASE,wait_until='networkidle');assert await page.locator('.library-grid article').count()==len(SLUGS)
        await page.screenshot(path=str(OUT/'library-desktop.png'),full_page=True)
        await page.goto(BASE+'/rotina21/',wait_until='networkidle')
        await page.locator('#chapters button').filter(has_text=re.compile(r'^Dia 1 —')).click()
        first=page.locator('#fields textarea').first
        await first.fill('Registro sintético: organizar os documentos de teste.')
        await page.locator('#done').check();assert '1 de 21' in await page.locator('#progressText').inner_text()
        await page.reload(wait_until='networkidle');await page.locator('#chapters button').filter(has_text=re.compile(r'^Dia 1 —')).click()
        assert await page.locator('#fields textarea').first.input_value()=='Registro sintético: organizar os documentos de teste.'
        async with page.expect_download() as info:await page.locator('#export').click()
        download=await info.value;backup=OUT/'rotina-backup.json';await download.save_as(backup)
        data=json.loads(backup.read_text());assert data['product']=='rotina21'
        page.once('dialog',lambda d:d.accept());await page.locator('#clear').click();assert '0 de 21' in await page.locator('#progressText').inner_text()
        await page.locator('#import').set_input_files(backup)
        await page.locator('#backupStatus').filter(has_text='Cópia importada').wait_for()
        await page.locator('#chapters button').filter(has_text=re.compile(r'^Dia 1 —')).click()
        assert 'Registro sintético' in await page.locator('#fields textarea').first.input_value()
        results['daily_save_reload_export_clear_import']=True
        evil='<img src=x onerror="window.__collectionXss=true">'
        data['data']['responses']['2']['fields']['0']=evil
        await page.locator('#import').set_input_files({'name':'safe-text-test.json','mimeType':'application/json','buffer':json.dumps(data).encode()})
        await page.locator('#backupStatus').filter(has_text='Cópia importada').wait_for()
        assert await page.locator('#fields textarea').first.input_value()==evil
        assert await page.evaluate('window.__collectionXss === undefined')
        results['imported_text_not_interpreted_as_html']=True
        await page.goto(BASE+'/rainha-da-casa/',wait_until='networkidle');await page.locator('#toolTab').click()
        await page.locator('#toolContent input[type=text]').nth(0).fill('Pessoa de teste')
        await page.locator('#toolContent input[type=text]').nth(1).fill('Segunda')
        await page.reload(wait_until='networkidle');await page.locator('#toolTab').click()
        assert await page.locator('#toolContent input[type=text]').first.input_value()=='Pessoa de teste'
        results['household_planning_persists']=True
        await page.goto(BASE+'/croche-do-zero/',wait_until='networkidle');await page.locator('#toolTab').click()
        await page.get_by_role('button',name='+ 1 ponto',exact=True).click();await page.get_by_role('button',name='+ 1 ponto',exact=True).click()
        assert await page.locator('.counter').inner_text()=='2'
        await page.get_by_role('button',name='Registrar e avançar volta').click()
        assert 'Volta 2 de 13' in await page.locator('#toolContent h3').inner_text();assert await page.locator('.counter').inner_text()=='0'
        await page.reload(wait_until='networkidle');await page.locator('#toolTab').click();assert 'Volta 2 de 13' in await page.locator('#toolContent h3').inner_text()
        results['crochet_counter_and_rounds_persist']=True
        await page.goto(BASE+'/receitas-faceis/',wait_until='networkidle');await page.locator('#toolTab').click()
        await page.locator('select[data-day="0"][data-meal="0"]').select_option('0')
        await page.locator('select[data-day="0"][data-meal="1"]').select_option('1')
        await page.locator('#toolContent > label select').select_option('2')
        text=await page.locator('#shoppingList').inner_text();assert '180 g · cebola' in text;assert '40 ml · azeite' in text
        await page.locator('#shoppingList input').first.check()
        await page.reload(wait_until='networkidle');await page.locator('#toolTab').click();assert await page.locator('#shoppingList input').first.is_checked()
        await page.locator('#import').set_input_files(backup);await page.locator('#backupStatus').filter(has_text='não pertence').wait_for()
        assert '180 g · cebola' in await page.locator('#shoppingList').inner_text()
        results['shopping_aggregation_scale_and_persistence']=True;results['cross_product_import_rejected_without_overwrite']=True
        await page.goto(BASE+'/21-dias-com-deus/',wait_until='networkidle')
        await page.locator('#chapters button').filter(has_text=re.compile(r'^Dia 1 —')).click()
        assert 'Lucas 10:38' in await page.locator('#chapterBody').inner_text()
        await page.locator('#fields textarea').first.fill('Reflexão sintética de teste, sem dados pessoais.')
        await page.locator('#done').check();assert '1 de 21' in await page.locator('#progressText').inner_text()
        results['devotional_reading_and_journal']=True
        for slug in [s for s in SLUGS if s in ('primeiros-dias','cada-crianca')]:
            await page.goto(BASE+'/'+slug+'/',wait_until='networkidle');await page.locator('#toolTab').click()
            assert 'não são criptografados' in await page.locator('#toolContent').inner_text()
            assert await page.locator('#toolContent textarea').count()==4
            assert await page.locator('#toolContent select').count()==0
            if slug=='primeiros-dias':
                text=await page.locator('#toolContent').inner_text();assert '38 °C' in text and 'SAMU 192' in text
            await page.locator('#toolContent textarea').first.fill('Situação fictícia de teste, sem identificação.')
            await page.reload(wait_until='networkidle');await page.locator('#toolTab').click()
            assert await page.locator('#toolContent textarea').first.input_value()=='Situação fictícia de teste, sem identificação.'
            async with page.expect_download() as info:await page.locator('#export').click()
            backup_support=OUT/(slug+'-backup.json');await (await info.value).save_as(backup_support)
            page.once('dialog',lambda d:d.accept());await page.locator('#clear').click()
            assert await page.locator('#toolContent textarea').first.input_value()==''
            await page.locator('#import').set_input_files(backup_support)
            await page.locator('#backupStatus').filter(has_text='Cópia importada').wait_for()
            assert await page.locator('#toolContent textarea').first.input_value()=='Situação fictícia de teste, sem identificação.'
            results[slug+'_private_plan_reload_backup_restore']=True
        mobile=await browser.new_context(viewport={'width':390,'height':844},is_mobile=True,device_scale_factor=1,locale='pt-BR')
        mp=await mobile.new_page();mp.on('pageerror',lambda e:errors.append(str(e)))
        results['mobile_no_horizontal_overflow']={}
        for slug in SLUGS:
            await mp.goto(BASE+'/'+slug+'/',wait_until='networkidle')
            assert await mp.locator('#chapterTitle').inner_text()
            await mp.locator('#toolTab').click()
            ok=await mp.evaluate('document.documentElement.scrollWidth<=innerWidth')
            results['mobile_no_horizontal_overflow'][slug]=ok;assert ok,slug
            await mp.screenshot(path=str(OUT/(slug+'-mobile.png')),full_page=True)
        await page.goto(BASE+'/rotina21/',wait_until='networkidle');await page.locator('#toolTab').click()
        await page.screenshot(path=str(OUT/'rotina-desktop.png'),full_page=True)
        assert not errors,errors;results['uncaught_browser_errors']=errors
        await browser.close()
    (OUT/'browser-report.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print(json.dumps(results,ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--base',default=BASE)
    parser.add_argument('--out',type=Path,default=OUT)
    parser.add_argument('--slugs',nargs='+',default=SLUGS)
    args=parser.parse_args();BASE=args.base;OUT=args.out.resolve();SLUGS=args.slugs
    asyncio.run(main())
