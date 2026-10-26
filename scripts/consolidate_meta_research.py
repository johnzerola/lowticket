"""Consolida IDs públicos e preserva limites, sem republicar o texto dos anúncios."""
import hashlib,json
from collections import Counter
from pathlib import Path
from scripts.meta_ad_observations import parse_ads

FOLDER=Path('market_research/2026-10-21/browser_ads_audit')
COUNTRIES={'BR':'Brazil','US':'United States','MX':'Mexico','ES':'Spain'}
def main():
    private=Path('.data/meta-market-research');private.mkdir(parents=True,exist_ok=True)
    primary_path=FOLDER/'mcp_meta_results.json'
    primary=json.loads(primary_path.read_text())
    for q in primary['markets']:
        text=q.pop('excerpt','')
        path=private/f'primary-{q["country_requested"]}.txt'
        if text:path.write_text(text,encoding='utf-8')
        elif path.exists():text=path.read_text(encoding='utf-8')
        q['observed_at']=q['checked_at']
        q['ads_confirmed']=parse_ads(text,q['observed_at'],q['country_requested'],q['query'])
        q['country_filter_observed']=COUNTRIES[q['country_requested']] in text.splitlines()
        q['source_text_sha256']=hashlib.sha256(text.encode()).hexdigest()
        q['source_was_excerpt']=True
    primary_path.write_text(json.dumps(primary,ensure_ascii=False,indent=2),encoding='utf-8')
    queries=json.loads((FOLDER/'market_queries.json').read_text())
    for index,q in enumerate(queries):
        path=private/f'{index:02d}-{q["country_requested"]}.txt'
        if path.exists():q['ads']=parse_ads(path.read_text(),q['observed_at'],q['country_requested'],q['query'])
        q['country_filter_observed']=COUNTRIES[q['country_requested']] in q.get('country_visible','')
    (FOLDER/'market_queries.json').write_text(json.dumps(queries,ensure_ascii=False,indent=2),encoding='utf-8')
    refined_path=FOLDER/'refinement_queries.json'
    refined=json.loads(refined_path.read_text()) if refined_path.exists() else []
    for index,q in enumerate(refined):
        path=private/f'refined-{index:02d}-{q["country_requested"]}.txt'
        if path.exists():q['ads']=parse_ads(path.read_text(),q['observed_at'],q['country_requested'],q['query'])
        q['country_filter_observed']=COUNTRIES[q['country_requested']] in q.get('country_visible','')
    if refined:refined_path.write_text(json.dumps(refined,ensure_ascii=False,indent=2),encoding='utf-8')
    all_queries=[dict(q,ads=q['ads_confirmed']) for q in primary['markets']]+queries+refined
    unique={}
    for q in all_queries:
        for ad in q.get('ads',[]):
            if ad['ad_id'] not in unique:
                unique[ad['ad_id']]=dict(ad,observed_under_filters=[],observations=[],date_conflict=False)
            target=unique[ad['ad_id']]
            if target.get('reported_start_date')!=ad.get('reported_start_date'):target['date_conflict']=True
            if q['country_requested'] not in target['observed_under_filters']:target['observed_under_filters'].append(q['country_requested'])
            target['observations'].append({'country_filter':q['country_requested'],'country_filter_observed':q['country_filter_observed'],'query':q['query'],'query_url':q['url'],'observed_at':q['observed_at']})
    summary={'queries_executed':len(all_queries),'queries_with_observed_country_filter':sum(q['country_filter_observed'] for q in all_queries),'distinct_library_ids':len(unique),'distinct_advertisers_identified':len({x['advertiser'] for x in unique.values() if x.get('advertiser')}),'per_country_distinct_ids':{c:len({a['ad_id'] for q in all_queries if q['country_requested']==c for a in q.get('ads',[])}) for c in COUNTRIES},'date_conflicts':sum(a['date_conflict'] for a in unique.values()),'scope':'Cards inicialmente carregados de buscas amplas; grupos e IDs podem se sobrepor. Não é censo de anúncios ou prova de desempenho. Países não são mercados independentes quando o mesmo ID reaparece.'}
    (FOLDER/'ad_observations.json').write_text(json.dumps({'summary':summary,'observations':list(unique.values())},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    for country in COUNTRIES:
        print('\nOLDEST OBSERVED',country)
        candidates=[a for a in unique.values() if country in a['observed_under_filters'] and a['active_marker_observed'] and a.get('days_since_reported_start') is not None]
        for a in sorted(candidates,key=lambda x:x['days_since_reported_start'],reverse=True)[:10]:print(a['ad_id'],a['advertiser'],a['reported_start_date'],a['days_since_reported_start'],a['query'])
if __name__=='__main__':main()
