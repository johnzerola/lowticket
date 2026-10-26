"""Read-only local stack hub and explicit profile controls for BrandOS."""
import argparse
import concurrent.futures
import html
import json
import re
import os
import signal
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
STATE=ROOT/'.data/stack'
CONFIG=ROOT/'config/stack'
ENDPOINTS={
 'hub':('http://127.0.0.1:8300/api/health','Painel BrandOS'),
 'n8n':('http://127.0.0.1:8310/healthz','Workflows manuais'),
 'growthbook':('http://127.0.0.1:8320','Experimentos'),
 'mautic':('http://127.0.0.1:8330','E-mail e segmentação'),
 'postiz':('http://127.0.0.1:8340','Publicação social'),
 'swipefile':('http://127.0.0.1:8350','Referências de anúncios — demo'),
 'astro':('http://127.0.0.1:8370','Páginas e blog — prévia'),
 'posthog':('http://127.0.0.1:8380','Analytics'),
 'paperclip':('http://127.0.0.1:3100/api/health','Planejamento e tarefas'),
 'books':('http://127.0.0.1:8093','Sete livros — coleção 2.0'),
}

def load(path):return json.loads(path.read_text())

def products():
    books=[]
    for path in sorted((ROOT/'products/collection-v2').glob('*/book.json')):
        b=load(path)
        books.append({'slug':b['slug'],'title':b['title'],'subtitle':b['subtitle'],'kind':b['kind'],'validation':b['validation'],'content_sections':len(b['chapters']),'delivery':['ebook.pdf','ebook.epub','ebook.docx','caderno-preenchivel.pdf','index.html'],'source':str(path.relative_to(ROOT)),'checkout_enabled':False,'clinical_review_required':b['kind'] in ('care','education'),'companion_included':True})
    return books

def probe(item):
    key,(url,label)=item
    try:
        with urllib.request.urlopen(url,timeout=1.5) as response:
            status=response.status;response.read(256)
        return key,{'url':url,'label':label,'http':status,'responding':True}
    except urllib.error.HTTPError as exc:
        return key,{'url':url,'label':label,'http':exc.code,'responding':exc.code in (401,403),'note':'Autenticação ou configuração pode ser necessária.'}
    except (urllib.error.URLError,TimeoutError,OSError):return key,{'url':url,'label':label,'http':None,'responding':False}

def status():
    manifest=ROOT/'tooling/requested-stack-sources.lock.json'
    sources=load(manifest)['sources'] if manifest.exists() else []
    skills=load(ROOT/'tooling/requested-stack-skills.lock.json')['adapters']
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:endpoints=dict(pool.map(probe,ENDPOINTS.items()))
    return {'mode':'local_setup_no_commercial_connections','sources':[{'repository':x['repository'],'commit':x.get('commit'),'available':x.get('status')=='downloaded' and (ROOT/x['source_path']).is_dir(),'policy':x.get('use_policy'),'inert_links':len(x.get('inert_links',[]))} for x in sources],'skills':skills,'products':products(),'endpoints':endpoints,'runtime_report':load(STATE/'runtime-report.json') if (STATE/'runtime-report.json').exists() else {},'connections':{'meta_account':False,'social_channels':False,'checkout':False,'smtp':False,'paid_model_generation':False},'note':'HTTP respondendo não significa conta configurada, integração externa ou resultado comercial.'}

def check():
    data=status();errors=[]
    for source in data['sources']:
        if not source['available'] or not re.fullmatch('[a-f0-9]{40}',source.get('commit') or ''):errors.append('Fonte indisponível: '+source['repository'])
    if len(data['sources'])!=21:errors.append('A lista precisa conter os 21 repositórios selecionados.')
    for adapter in data['skills']:
        if not (ROOT/adapter['path']/'SKILL.md').is_file():errors.append('Skill ausente: '+adapter['skill'])
    if (ROOT/'.agents/skills/brandy').exists():errors.append('Brandy não deve ser ativado com licença indefinida.')
    if len(data['products'])!=7:errors.append('São esperados sete contextos de produto.')
    cmd=['docker','compose','--env-file',str(STATE/'runtime.env'),'-f',str(CONFIG/'compose.json'),'--profile','*','config','--quiet']
    result=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
    if result.returncode:errors.append('Compose inválido: '+result.stderr[:400])
    workflow=load(CONFIG/'workflows/product-context.json')
    if workflow['active'] or any(n['type'] not in ('n8n-nodes-base.manualTrigger','n8n-nodes-base.httpRequest') for n in workflow['nodes']):errors.append('O workflow deve ser manual, sem publicação automática.')
    report={'source_and_config_checks_passed':not errors,'errors':errors,'sources':len(data['sources']),'adapters':len(data['skills']),'products':len(data['products']),'compose_valid':result.returncode==0,'workflow_active':workflow['active'],'scope':'Fonte, roteamento e configuração. Não representa validação de todos os runtimes ou contas externas.'}
    STATE.mkdir(parents=True,exist_ok=True);(STATE/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    return report

def control(action,profile):
    if profile=='posthog':
        if action=='up' and shutil.disk_usage(ROOT).free<40*1024**3:raise SystemExit('PostHog tem 39 serviços nesta revisão. O host precisa de pelo menos 40 GiB livres para esta tentativa; runtime e GeoIP ainda exigem validação. Veja docs/REQUESTED_STACK_SETUP.md.')
        file=STATE/'posthog/resolved-private.json'
        if not file.is_file():raise SystemExit('Prepare a receita PostHog primeiro.')
        raise SystemExit(subprocess.call(['docker','compose','-f',str(file),*(['up','-d'] if action=='up' else ['stop'])],cwd=file.parent))
    if shutil.disk_usage(ROOT).free<8*1024**3 and action=='up':raise SystemExit('Há menos de 8 GiB livres. Não iniciar novos downloads de imagens neste ambiente.')
    command=['docker','compose','--env-file',str(STATE/'runtime.env'),'-f',str(CONFIG/'compose.json'),'--profile',profile]
    if action=='up':command+=['up','-d']
    else:
        services=[name for name,s in load(CONFIG/'compose.json')['services'].items() if profile in s['profiles']]
        command+=['stop',*services]
    raise SystemExit(subprocess.call(command,cwd=ROOT))

def local_processes(action):
    registry=STATE/'processes.json';running=load(registry) if registry.exists() else {}
    if action=='stop-local':
        for name,record in running.items():
            try:
                actual=Path(f'/proc/{record["pid"]}/cmdline').read_bytes().split(b'\0')
                if [x.decode() for x in actual if x]!=record.get('signature',record['command']):continue
                if os.getpgid(record['pid'])==record['pid']:os.killpg(record['pid'],signal.SIGTERM)
            except (FileNotFoundError,ProcessLookupError):pass
        registry.write_text('{}\n');print('Processos iniciados pelo controlador foram sinalizados; volumes preservados.');return
    commands={
      'hub':[sys.executable,'-m','factory.stack','serve'],
      'swipefile':[str(ROOT/'.data/tools/swipefile/node_modules/.bin/vite'),'preview','--host','127.0.0.1','--port','8350','--strictPort'],
      'astro':[sys.executable,'-m','http.server','8370','--bind','127.0.0.1','--directory',str(ROOT/'sites/storefront/dist')],
      'books':[sys.executable,'-m','http.server','8093','--bind','127.0.0.1','--directory',str(ROOT/'.data/artifacts/collection-v2')],
      'n8n':[sys.executable,str(ROOT/'scripts/n8n.py'),'start'],
    }
    cwd={'swipefile':ROOT/'.data/tools/swipefile'}
    logs=STATE/'logs';logs.mkdir(parents=True,exist_ok=True)
    children=[]
    for name,command in commands.items():
        if probe((name,ENDPOINTS[name]))[1]['responding']:continue
        with (logs/(name+'.log')).open('ab') as output:
            process=subprocess.Popen(command,cwd=cwd.get(name,ROOT),stdin=subprocess.DEVNULL,stdout=output,stderr=subprocess.STDOUT,start_new_session=True)
        try:signature=[x.decode() for x in Path(f'/proc/{process.pid}/cmdline').read_bytes().split(b'\0') if x]
        except FileNotFoundError:signature=command
        running[name]={'pid':process.pid,'command':command,'signature':signature}
        children.append(process)
    registry.write_text(json.dumps(running,indent=2)+'\n');print('Prévias e runtimes locais iniciados. Mantenha este terminal aberto. Confira status; contas e publicações externas permanecem sem conexão.',flush=True)
    try:
        while any(p.poll() is None for p in children):time.sleep(1)
    except KeyboardInterrupt:local_processes('stop-local')

def render(data):
    sources=''.join('<tr><td>'+html.escape(x['repository'])+'</td><td>'+('Fonte disponível' if x['available'] else 'Pendente')+'</td><td>'+('Referência; licença pendente' if x['policy']=='reference_only_pending_license' else 'Ver licença e estágio do runtime')+'</td></tr>' for x in data['sources'])
    apps=''.join('<li><a href="'+html.escape(x['url'])+'">'+html.escape(key+' — '+x['label'])+'</a>: '+('responde' if x['responding'] else 'não iniciado / indisponível')+'</li>' for key,x in data['endpoints'].items() if key!='hub')
    books=''.join('<li><strong>'+html.escape(b['title'])+'</strong> — '+html.escape(b['validation'])+'</li>' for b in data['products'])
    return '''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>BrandOS — Ferramentas e operação local</title><style>body{margin:0;background:#f5f0e7;color:#183e37;font:16px/1.65 system-ui,sans-serif}main{max-width:1050px;margin:auto;padding:40px 24px}h1{font:42px/1.1 Georgia,serif}h2{font:28px Georgia,serif;margin-top:40px}a{color:#183e37;text-underline-offset:3px}table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;border-bottom:1px solid #bbc6be;padding:10px;vertical-align:top;overflow-wrap:anywhere}li{margin:10px 0}.notice{border-left:4px solid #183e37;background:#fff9;padding:16px}code{overflow-wrap:anywhere}@media(max-width:600px){main{padding:24px 16px}h1{font-size:32px}td,th{padding:7px;font-size:12px}}</style><main><p>BRANDOS · AMBIENTE LOCAL</p><h1>Ferramentas, fontes<br>e estado real.</h1><p class="notice">21 repositórios selecionados, sete adaptadores e sete produtos. Arquivos disponíveis, aplicativo respondendo e conta externa conectada são estados diferentes. Checkout, canais sociais, SMTP e geração paga por API estão sem conexão.</p><p><a href="/api/status">Estado em JSON</a> · <a href="/api/products">Contextos dos produtos</a> · <a href="/setup">Instalação e limites</a></p><h2>Aplicativos e prévias</h2><ul>'''+apps+'''</ul><h2>Fontes e licença</h2><table><thead><tr><th>Repositório</th><th>Arquivos</th><th>Uso</th></tr></thead><tbody>'''+sources+'''</tbody></table><h2>Produtos e revisão</h2><ul>'''+books+'''</ul><p>Planejamento no Paperclip. Workflows do n8n permanecem manuais e inativos; não há publicação automática.</p></main></html>'''

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        if self.headers.get('Host') not in (f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'):
            self.send_error(403);return
        path=urlsplit(self.path).path;mime='application/json; charset=utf-8';code=200
        if path=='/api/health':body=json.dumps({'ok':True,'mode':'local_read_only'})
        elif path=='/api/status':body=json.dumps(status(),ensure_ascii=False)
        elif path=='/api/products':body=json.dumps(products(),ensure_ascii=False)
        elif path.startswith('/api/products/'):
            product=next((b for b in products() if b['slug']==path.split('/')[-1]),None)
            code=200 if product else 404;body=json.dumps(product or {'error':'Produto não encontrado'},ensure_ascii=False)
        elif path=='/':mime='text/html; charset=utf-8';body=render(status())
        elif path=='/setup':mime='text/plain; charset=utf-8';body=(ROOT/'docs/REQUESTED_STACK_SETUP.md').read_text()
        else:code=404;body=json.dumps({'error':'Não encontrado'})
        raw=body.encode();self.send_response(code);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(raw)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('X-Robots-Tag','noindex,nofollow');self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'");self.end_headers();self.wfile.write(raw)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['status','check','serve','up','stop','start-local','stop-local']);parser.add_argument('--profile',choices=['automation','experiments','email','social','posthog'],default='automation');parser.add_argument('--port',type=int,default=8300);args=parser.parse_args()
    if args.action=='serve':ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
    elif args.action in ('up','stop'):control(args.action,args.profile)
    elif args.action in ('start-local','stop-local'):local_processes(args.action)
    else:
        result=check() if args.action=='check' else status();print(json.dumps(result,ensure_ascii=False,indent=2))
        if args.action=='check' and result['errors']:raise SystemExit(1)

if __name__=='__main__':main()
