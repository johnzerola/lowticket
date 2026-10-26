import concurrent.futures,json,re,urllib.request,urllib.error
from datetime import datetime,timezone
from pathlib import Path
from zoneinfo import ZoneInfo
output_dir = Path("market_research") / datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat()
output_dir.mkdir(parents=True, exist_ok=True)
sources={
'Meta Ad Library':'https://www.facebook.com/ads/library/',
'Meta API':'https://www.facebook.com/ads/library/api/',
'TikTok Creative Center':'https://ads.tiktok.com/business/creativecenter/',
'Google Transparency':'https://adstransparency.google.com/',
'Hotmart Marketplace':'https://hotmart.com/pt-br/marketplace',
'Kiwify ranking':'https://ajuda.kiwify.com.br/pt-br/article/como-funciona-o-ranking-de-produtos-no-marketplace-de-afiliados-1883uom/',
'Cakto':'https://www.cakto.com.br/developers',
'Reclame Aqui':'https://www.reclameaqui.com.br/',
'Google Trends':'https://trends.google.com/trends/',
'Google conteúdo IA':'https://developers.google.com/search/docs/fundamentals/using-gen-ai-content',
'Paperclip':'https://raw.githubusercontent.com/paperclipai/paperclip/master/README.md',
'Astro':'https://raw.githubusercontent.com/withastro/astro/main/LICENSE'
}
def check(pair):
 name,url=pair
 result={'name':name,'url':url,'checked_at':datetime.now(timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'BrandOS-Research/0.1'})
  with urllib.request.urlopen(req,timeout=18) as response:
   raw=response.read(1000000).decode('utf-8','replace')
   title=re.search(r'<title[^>]*>(.*?)</title>',raw,re.S)
   result.update(status=response.status,final_url=response.url,title=re.sub(r'\s+',' ',title.group(1)) if title else None,bytes_sampled=len(raw),limitation='Resposta HTTP não comprova acesso a dados de mercado; coleta sem navegador ou login.')
   if name=='Paperclip':
    result['readme_excerpt']=raw[:14000]
 except Exception as error:
  result.update(status=getattr(error,'code',None),error=str(error),limitation='Não contornado; requer verificação em navegador autorizado.')
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 results=list(pool.map(check,sources.items()))
with open(output_dir / 'source_access.json','w') as f:json.dump(results,f,ensure_ascii=False,indent=2)
for item in results:print(item['name'],item.get('status'),item.get('title') or item.get('error') or 'texto')
