"""Lê apenas páginas públicas, sem login, compra, endpoints privados ou mídia.
Resultados são amostras de oferta, não volume de vendas ou pesquisa exaustiva.
"""
import concurrent.futures
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

QUERIES = {
 'pets': ('filhote', [0, 2, 5]),
 'familia': ('organização familiar', [5, 11]),
 'casais': ('perguntas para casais', [4, 5, 7]),
 'rotina': ('rotina visual', [2, 10]),
 'devocional': ('devocional casal', [0, 1, 5]),
}

def read_page(url):
    with urllib.request.urlopen(url, timeout=25) as response:
        text = response.read(2_000_000).decode('utf-8', 'replace')
    match = re.search(r'<script[^>]+id="__NEXT_DATA__"[^>]*>(.*?)</script>', text, re.S)
    if not match:
        raise ValueError('HTML sem dados públicos de página reconhecidos')
    return json.loads(match[1])['props']['pageProps']

def collect(pair):
    key, (term, indexes) = pair
    search_url = 'https://hotmart.com/pt-br/marketplace/produtos?' + urllib.parse.urlencode({'q': term})
    result = {'hypothesis': key, 'query': term, 'search_url': search_url, 'checked_at': datetime.now(timezone.utc).isoformat(), 'selection': 'Amostra intencional entre a primeira página; índices registrados, sem estimar tamanho do mercado.', 'indexes': indexes, 'offers': []}
    try:
        results = read_page(search_url)['resultsData']['requestData']['results']
        for index in indexes:
            item = results[index]
            url = f'https://hotmart.com/pt-br/marketplace/produtos/{item["slug"]}/{item["producerReferenceCode"]}'
            record = {'url': url, 'title': item['title'], 'price': None, 'price_status': 'Não fornecido no HTML público coletado; não estimar.', 'listing_rating': item.get('rating'), 'listing_reviews': item.get('totalReviews')}
            try:
                page = read_page(url)
                profile = page['profile']; product = profile['product']
                record.update(title=product['name'], country=product.get('targetCountry'), language=product.get('language'), format=product.get('formatAsEnum'), page_count=product.get('dataSheet', {}).get('pages'), warranty_days_claimed=product.get('dataSheet', {}).get('warranty'), review_summary=profile.get('customerReview'), checkout_url=product.get('cta', {}).get('link'), checked_at=datetime.now(timezone.utc).isoformat())
                # Conteúdo textual usado somente para análise local; não é republicado no relatório.
                private = Path('.data/research'); private.mkdir(parents=True, exist_ok=True)
                (private / f'{key}-{index}.txt').write_text(product.get('copy','')+'\n'+product.get('advantages',''), encoding='utf-8')
            except Exception as error:
                record['detail_error'] = str(error)
            result['offers'].append(record)
    except Exception as error:
        result['error'] = str(error)
    return result

if __name__ == '__main__':
    folder = Path('market_research') / datetime.now(ZoneInfo('America/Sao_Paulo')).date().isoformat()
    folder.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(collect, QUERIES.items()))
    (folder / 'hotmart_observations.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
    for item in results:
        print(item['hypothesis'], len(item['offers']), item.get('error',''))
