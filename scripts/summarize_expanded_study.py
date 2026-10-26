"""Resume metadados públicos sem converter persistência em ROI ou vendas."""
import csv,json
from pathlib import Path
P=Path('market_research/2026-10-21/expanded_study')
COUNTRIES={'BR':'Brazil','US':'United States','MX':'Mexico','ES':'Spain','PL':'Poland','DE':'Germany','AT':'Austria'}
def main():
 data=json.loads((P/'queries.json').read_text())
 rows=[];unique={}
 for q in data:
  confirmed=(q.get('country_visible') or '').replace('\u200b','').strip()==COUNTRIES[q['country_requested']]
  eligible=[a for a in q['ads'] if confirmed and a.get('active_marker_observed') and (a.get('days_since_reported_start') or 0)>30]
  rows.append({'country':q['country_requested'],'query':q['query'],'http_status':q.get('http_status'),'country_confirmed':confirmed,'cards_loaded':len(q['ads']),'active_and_older_than_30_days':len(eligible),'ids':';'.join(a['ad_id'] for a in eligible),'error':q.get('error','')})
  for a in q['ads']:
   if confirmed:unique.setdefault(a['ad_id'],a)
 with (P/'query_matrix.csv').open('w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
 summary={'query_count':len(data),'unique_ids_country_confirmed':len(unique),'active_and_older_than_30_days_unique':sum(bool(a.get('active_marker_observed')) and (a.get('days_since_reported_start') or 0)>30 for a in unique.values()),'countries':{c:{'queries':sum(q['country']==c for q in rows),'confirmed_queries':sum(q['country']==c and q['country_confirmed'] for q in rows),'cards':sum(q['cards_loaded'] for q in rows if q['country']==c),'eligible_card_occurrences':sum(q['active_and_older_than_30_days'] for q in rows if q['country']==c)} for c in COUNTRIES},'limitation':'Amostra dos primeiros cards; contagens brutas incluem irrelevantes, não medem demanda nem competição. Data antiga + ativo não prova continuidade ou vendas.'}
 (P/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
 print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
