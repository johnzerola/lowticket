"""Gera pautas e carrosséis HTML locais. Não usa IA remota nem publica posts."""
import html,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def build(out):
 products=json.loads((ROOT/'products/catalog.json').read_text());articles=json.loads((ROOT/'content/blog/articles.json').read_text());out.mkdir(parents=True,exist_ok=True)
 jobs=[]
 for product in products:
  article=next(a for a in articles if a['product']==product['slug'])
  scenes=[{'title':product['variants'][0],'body':product['description']},{'title':article['sections'][0]['heading'],'body':article['sections'][0]['text']},{'title':'Experimente um primeiro passo','body':product['sample']},{'title':'Conheça a proposta','body':'Produto em desenvolvimento. Veja a amostra antes de decidir.'}]
  job={'schema_version':1,'id':product['slug']+'-intro-v1','product':product['slug'],'status':'draft','human_review_required':True,'published_at':None,'caption':product['variants'][0]+'\n\n'+product['sample']+'\n\nVeja a proposta e seu estágio de desenvolvimento no link.','cta_path':'/produto/'+product['slug']+'/','sources':['products/catalog.json','content/blog/articles.json'],'asset_rights':'Texto original; sem mídia de terceiros. Imagens/voz não geradas.','formats':['instagram_carousel','short_video_storyboard'],'scenes':scenes,'video':{'width':1080,'height':1920,'duration_seconds':12,'status':'storyboard_only','renderer_candidate':'hyperframes@0.8.185','voiceover':None,'images':None},'headline_variants':product['variants']}
  file=out/(product['slug']+'.json');file.write_text(json.dumps(job,ensure_ascii=False,indent=2))
  slides=''.join('<section><small>PRÉVIA EDITORIAL · '+html.escape(product['name'])+'</small><h1>'+html.escape(s['title'])+'</h1><p>'+html.escape(s['body'])+'</p><footer>'+str(i+1)+' / '+str(len(scenes))+'</footer></section>' for i,s in enumerate(scenes))
  document='<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(product['name'])+'</title><style>body{margin:0;background:#f7f5ed;color:#193c33;font:24px/1.5 system-ui}section{box-sizing:border-box;width:1080px;min-height:1080px;padding:90px;border-bottom:8px solid #193c33;display:flex;flex-direction:column}h1{font-size:64px;line-height:1.12;letter-spacing:-2px}p{font-size:32px}small{font-size:18px;letter-spacing:2px}footer{margin-top:auto;padding-top:50px} @media(max-width:1080px){section{width:100%;min-height:100vh;padding:8vw}h1{font-size:clamp(30px,6vw,64px)}p{font-size:clamp(20px,3vw,32px)}}</style>'+slides+'</html>'
  (out/(product['slug']+'-carousel.html')).write_text(document);jobs.append(job)
 (out/'queue.json').write_text(json.dumps({'mode':'local_drafts_only','jobs':jobs},ensure_ascii=False,indent=2));return jobs
if __name__=='__main__':print('Prepared',len(build(ROOT/'.data/content-jobs')),'draft packages; no account connected or post published.')
