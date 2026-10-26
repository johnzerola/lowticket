"""Anexa observações de preço, preservando notas antigas e edições humanas."""
import argparse
import hashlib
import json
from pathlib import Path
from brandos.app import connect, now


def import_prices(db_path, filename):
    records=json.loads(Path(filename).read_text(encoding='utf-8'))
    db=connect(db_path)
    result={'added':0,'skipped':0}
    try:
        db.execute('CREATE TABLE IF NOT EXISTS research_import (key TEXT PRIMARY KEY, row_id INTEGER NOT NULL)')
        with db:
            for record in records:
                br=record.get('selected_country')=='BR'
                if br:
                    record=dict(record)
                    record['amount']=record.get('cash_price_brl') if record.get('cash_price_brl') is not None else record.get('single_displayed_price_brl')
                    record['currency']='BRL' if record['amount'] is not None else None
                if record.get('amount') is None or not record.get('currency') or not record.get('checkout_url'):
                    result['skipped']+=1
                    continue
                digest=hashlib.sha256(json.dumps(record,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
                key='price:'+digest
                if db.execute('SELECT 1 FROM research_import WHERE key=?',(key,)).fetchone():
                    result['skipped']+=1
                    continue
                opportunity=db.execute('SELECT opportunity_id FROM evidence WHERE url=? ORDER BY id LIMIT 1',(record['offer_url'],)).fetchone()
                if not opportunity:
                    result['skipped']+=1
                    continue
                note=(f'Preço público observado: {record["displayed_price"]} ({record["currency"]}), oferta {record["title"]}. '
                      f'Coleta: {record["checked_at"]}. Contexto automático do checkout desta sessão, sem identificação nem compra. '
                      'Não é cotação confirmada para comprador no Brasil. Não houve conversão para BRL. Impostos finais e condições dependem do comprador. '
                      'Esta observação complementa o registro anterior em que o preço não estava disponível; não valida vendas ou margem.')
                if br:
                    label='Preço à vista explicitamente declarado' if record.get('cash_price_brl') is not None else 'Valor único exibido'
                    note=(f'{label}: BRL {record["amount"]:.2f}, oferta {record["title"]}. '
                          f'Coleta: {record["checked_at"]}; Brasil selecionado na interface pública, com HTTPS verificado. '
                          f'Preço principal exibido: {record["displayed_price"]}. '
                          f'Total do pagamento padrão exibido: BRL {record.get("default_payment_total_brl")}. '
                          'Parcelas e preço à vista são distintos. Não houve identificação, compra ou teste de entrega. '
                          'Não é venda nem evidência de lucratividade. Condições podem mudar; preserva observações anteriores.')
                cur=db.execute('INSERT INTO evidence(opportunity_id,kind,url,note,created_at) VALUES(?,?,?,?,?)',(opportunity['opportunity_id'],'observado',record['checkout_url'],note,now()))
                db.execute('INSERT INTO research_import VALUES(?,?)',(key,cur.lastrowid))
                result['added']+=1
    finally:db.close()
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--file',default='market_research/2026-10-21/checkout_prices.json')
    parser.add_argument('--db',default='.data/brandos.sqlite3')
    args=parser.parse_args()
    print(json.dumps(import_prices(args.db,args.file)))
