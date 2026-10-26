"""Normaliza somente metadados públicos observados; nunca estima ROI ou vendas."""
import re
from datetime import date,datetime

ID=re.compile(r'Library ID:\s*(\d{5,})')
DATE=re.compile(r'Started running on\s+([A-Z][a-z]{2}\s+\d{1,2},\s+\d{4})')

def parse_ads(text,observed_at,country,query):
    observed_date=date.fromisoformat(observed_at[:10])
    matches=list(ID.finditer(text));ads=[]
    for index,match in enumerate(matches):
        block=text[match.start():matches[index+1].start() if index+1<len(matches) else len(text)]
        advertiser=re.search(r'See (?:ad|summary) details\s*\n([^\n]+)\nSponsored',block)
        start=DATE.search(block)
        started=None
        if start:
            try:started=datetime.strptime(start[1],'%b %d, %Y').date()
            except ValueError:pass
        valid=bool(started and started<=observed_date)
        prefix=text[max(0,match.start()-80):match.start()]
        active=bool(re.search(r'\bActive\s*$',prefix.strip()))
        domains=list(dict.fromkeys(re.findall(r'\b[A-Z][A-Z0-9.-]*\.[A-Z]{2,}\b',block)))
        ads.append({'ad_id':match[1],'url':'https://www.facebook.com/ads/library/?id='+match[1],
                    'advertiser':advertiser[1].strip() if advertiser else None,
                    'reported_start_date':started.isoformat() if valid else None,
                    'days_since_reported_start':(observed_date-started).days if valid else None,
                    'active_marker_observed':active,'grouped_creative_count':int(re.search(r'(\d+) ads use this creative and text',block)[1]) if re.search(r'(\d+) ads use this creative and text',block) else None,'multiple_versions_label_observed':'This ad has multiple versions' in block,
                    'destination_domains_in_visible_text':domains,'country_filter_requested':country,'query':query,
                    'observed_at':observed_at,'roi':None,'roas':None,'spend':None,'sales':None,'virality':None,
                    'limitation':'Idade desde a data informada, não duração contínua nem prova de resultado. País é filtro da busca; língua e elegibilidade do produto exigem revisão.'})
    return ads
