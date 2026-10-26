"""Checagem de páginas públicas específicas; não interpreta HTML vazio como resultado."""
import concurrent.futures
import json
import re
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

QUERIES={
 'meta_filhote': 'https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=BR&q=filhote&search_type=keyword_unordered',
 'tiktok_top_ads':'https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en',
 'trends_brasil':'https://trends.google.com/trends/explore?geo=BR&hl=pt-BR&q=filhote,rotina%20visual,organiza%C3%A7%C3%A3o%20familiar',
 'reclame_aqui_busca':'https://www.reclameaqui.com.br/busca/?q=Guia%20Shiba%20Inu',
 'google_ads':'https://adstransparency.google.com/?region=BR',
}
class VisibleText(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.parts=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style'):self.skip+=1
 def handle_endtag(self,tag):
  if tag in ('script','style'):self.skip=max(0,self.skip-1)
 def handle_data(self,text):
  if not self.skip and text.strip():self.parts.append(text.strip())
def check(pair):
 key,url=pair
 record={'source':key,'url':url,'checked_at':datetime.now(timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(url,timeout=25) as r:
   s=r.read(2_000_000).decode('utf-8','replace');p=VisibleText();p.feed(s)
   record.update(http_status=r.status,visible_text_length=len('\n'.join(p.parts)),page_title=next(iter(re.findall(r'<title[^>]*>(.*?)</title>',s,re.S)),None),limitation='Verificação de acesso apenas. Texto e HTML não constituem confirmação de anúncios, volume de busca ou reclamações sobre um produto.')
   Path('.data/research').mkdir(parents=True,exist_ok=True)
   Path(f'.data/research/query-{key}.txt').write_text('\n'.join(p.parts),encoding='utf-8')
 except Exception as e:record['error']=str(e)
 return record
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:records=list(p.map(check,QUERIES.items()))
 Path('market_research/2026-10-21/query_access.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
 for r in records:print(r['source'],r.get('http_status'),r.get('visible_text_length'),r.get('error',''))
