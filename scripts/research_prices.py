"""Consulta apenas a página pública de checkout. Não preenche dados nem compra.
Não salva HTML/session tokens. Conserva moeda exibida, sem converter para reais.
"""
import argparse
import concurrent.futures
import html
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


def parse_price(text):
    match = re.search(r'data-testid="product-price"[^>]*>(.*?)</div>', text, re.S)
    if not match:
        return {'displayed_price': None, 'amount': None, 'currency': None, 'limitation': 'Preço principal não identificado no HTML público; não inferir de parcelas ou de outros produtos.'}
    display = html.unescape(re.sub('<[^>]+>', '', match[1])).strip()
    result = {'displayed_price': display, 'amount': None, 'currency': None}
    # Nuxt envia referências numéricas; leia só valores monetários, nunca tokens/sessões.
    data = re.search(r'<script[^>]+id="__NUXT_DATA__"[^>]*>(.*?)</script>', text, re.S)
    if not data:
        result['limitation'] = 'Valor exibido encontrado; moeda não confirmada por metadados.'
        return result
    nodes = json.loads(data[1])
    def scalar(ref):
        return nodes[ref] if type(ref) is int and 0 <= ref < len(nodes) else None
    candidates = set()
    for item in nodes:
        if isinstance(item, dict) and 'value' in item and 'currency' in item:
            value, currency = scalar(item['value']), scalar(item['currency'])
            if type(value) in (int,float) and isinstance(currency,str) and re.fullmatch('[A-Z]{3}',currency):
                candidates.add((value,currency))
    # Uma única combinação elimina ambiguidade entre upsells, parcelas e moedas.
    if len(candidates) == 1:
        value,currency = candidates.pop()
        raw = re.sub(r'[^\d,.]', '', display)
        normalized = raw.replace('.', '').replace(',', '.') if ',' in raw else raw
        if normalized and abs(float(normalized)-value) < .001:
            result.update(amount=value,currency=currency)
    result['limitation'] = 'Contexto automático desta sessão; não confirma preço para comprador no Brasil, impostos finais ou condições após identificação. Sem conversão cambial.'
    return result


def collect(offer):
    record = {'offer_url': offer['url'], 'title': offer['title'], 'checkout_url': offer.get('checkout_url'), 'checked_at': datetime.now(timezone.utc).isoformat(), 'operation': 'GET público; sem identificação ou compra'}
    url = offer.get('checkout_url','')
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.hostname != 'pay.hotmart.com' or parsed.username or parsed.password:
        return dict(record,error='Checkout fora do destino autorizado desta coleta; não requisitado.')
    try:
        with urllib.request.urlopen(url,timeout=25) as response:
            final = urlsplit(response.url)
            if final.hostname != 'pay.hotmart.com':
                return dict(record,error='Redirecionamento para outro destino; não interpretar preço.')
            text = response.read(2_000_000).decode('utf-8','replace')
            record.update(http_status=response.status,**parse_price(text))
    except Exception as error:
        record['error'] = str(error)
    return record

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder', default='market_research/2026-10-21')
    args = parser.parse_args()
    folder = Path(args.folder)
    groups = json.loads((folder/'hotmart_observations.json').read_text())
    offers = [dict(o,hypothesis=g['hypothesis']) for g in groups for o in g['offers']]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        records = list(pool.map(collect, offers))
    for offer,record in zip(offers,records):
        record['hypothesis'] = offer['hypothesis']
        print(record['title'],record.get('displayed_price'),record.get('currency'),record.get('error',''))
    output=folder/'checkout_prices.json'
    if output.exists():
        archive = folder/'history';archive.mkdir(exist_ok=True)
        stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        (archive/f'checkout_prices-{stamp}.json').write_bytes(output.read_bytes())
    output.write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
