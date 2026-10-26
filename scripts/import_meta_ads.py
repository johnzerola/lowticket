"""Anexa apenas a amostra revisada, com IDs estáveis e sem duplicação."""
import argparse,json
from pathlib import Path
from brandos.app import connect,now

def import_ads(db_path,file):
 records=json.loads(Path(file).read_text(encoding='utf-8'))
 db=connect(db_path);result={'added':0,'skipped':0}
 try:
  db.execute('CREATE TABLE IF NOT EXISTS research_import (key TEXT PRIMARY KEY,row_id INTEGER NOT NULL)')
  with db:
   for ad in records:
    key='meta-ad:'+ad['ad_id']+':'+ad['opportunity_key']
    opportunity=db.execute('SELECT row_id FROM research_import WHERE key=?',('2026-10-21:'+ad['opportunity_key'],)).fetchone()
    if not opportunity or db.execute('SELECT 1 FROM research_import WHERE key=?',(key,)).fetchone():
     result['skipped']+=1;continue
    note=(f'Biblioteca Meta, ID {ad["ad_id"]}; anunciante exibido: {ad["advertiser"]}. '
          f'Data inicial informada: {ad["reported_start_date"]}; {ad["days_since_reported_start"]} dias desde essa data na coleta, sem comprovar continuidade. '
          f'Marcador ativo observado: {ad["active_marker_observed"]}. Filtros de país em que apareceu: {", ".join(ad["observed_under_filters"])}. '
          f'Observação: {ad["observed_at"]}. Resumo original da alegação/oferta: {ad["original_summary"]} '
          'Vendas, gasto, viralidade, ROI e ROAS do concorrente indisponíveis. Tipo/relevância do produto são curadoria, não validação comercial.')
    row=db.execute('INSERT INTO evidence(opportunity_id,kind,url,note,created_at) VALUES(?,?,?,?,?)',(opportunity['row_id'],'observado',ad['url'],note,now()))
    db.execute('INSERT INTO research_import VALUES(?,?)',(key,row.lastrowid));result['added']+=1
 finally:db.close()
 return result
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--db',default='.data/brandos.sqlite3');parser.add_argument('--file',default='market_research/2026-10-21/browser_ads_audit/reviewed_ads.json');args=parser.parse_args()
 print(json.dumps(import_ads(args.db,args.file)))
