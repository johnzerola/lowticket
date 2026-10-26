"""Build versioned books and local interactive companions from original manuscripts."""
import argparse
import concurrent.futures
import html
import json
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.data/artifacts/collection-v1'
SLUGS=['rotina21','rainha-da-casa','21-dias-com-deus','croche-do-zero','receitas-faceis']
TYPST=ROOT/'.data/tools/typst/typst-x86_64-unknown-linux-musl/typst'
CHECK=ROOT/'.data/tools/epubcheck/epubcheck-5.4.0/epubcheck.jar'
FONTDIR=ROOT/'.data/artifacts/rotina21-editorial/assets'
SOURCE_ROOT=ROOT/'products'
EDITION='1.0'


def run(args, **kwargs):
    return subprocess.run([str(x) for x in args],capture_output=True,text=True,check=True,timeout=120,**kwargs)


def layout_body(body,book=None):
    # Keep each short exercise list together; this rule is scoped to the final appendix.
    head,marker,appendix=body.partition('<perguntas-de-apoio>')
    if not marker:return body
    per_page={'household':5,'education':6}.get((book or {}).get('kind'))
    if per_page:
        groups=re.split(r'(?m)(?=^== )',appendix)
        appendix=''.join(('#pagebreak()\n' if i>1 and (i-1)%per_page==0 else '')+part for i,part in enumerate(groups))
    return head+marker+'\n#show list: it => block(breakable: false, it)\n'+appendix


def book_markdown(book, fields=True):
    text='---\n'+f'title: {json.dumps(book["title"],ensure_ascii=False)}\nsubtitle: {json.dumps(book["subtitle"],ensure_ascii=False)}\nauthor: "BrandOS"\nlang: pt-BR\nrights: "Texto original. Edição {EDITION} para revisão e uso local."\n'+'---\n\n'
    for ch in book['chapters']:
        text+='# '+ch['title']+'\n\n'+ch['body']+'\n\n'
        if fields and ch.get('fields'):
            if book['kind']=='daily' and ch.get('day'):
                text+='## Meu registro\n\n'
                for question in ch['fields']:text+='**'+question+':**\n\n'+'\\_ '*24+'\n\n'
    prompts=[c for c in book['chapters'] if c.get('fields') and not (book['kind']=='daily' and c.get('day'))]
    if fields and prompts:
        text+='# Perguntas de apoio\n\nEscolha a pergunta que ajuda na sua leitura. Você pode responder em um caderno, no PDF preenchível ou nas atividades do complemento digital. Não é necessário responder a todas.'
        if book['kind'] in ('care','education'):text+=' Preserve a privacidade e leve dúvidas à equipe responsável.'
        text+='\n\n'
        for c in prompts:
            text+='## '+c['title']+'\n\n'+'\n'.join('- '+q+'?' if not q.endswith('?') else '- '+q for q in c['fields'])+'\n\n'
    return text


def typst_template(book):
    ink=book['theme']['ink'].lstrip('#')
    title=json.dumps(book['title'],ensure_ascii=False)
    font=json.dumps(book['theme']['heading_font'])
    paper='a4' if book['kind']=='recipes' else 'a5'
    cover_note='A capa é uma ilustração editorial e não uma fotografia de preparo ou execução.' if book['kind'] in ['recipes','crochet'] else 'Material educativo: escolha seu ritmo e adapte as atividades ao seu contexto.'
    return f'''#set document(title: {title}, author: "BrandOS")
#set page(paper: "{paper}", margin: (x: 15mm, y: 17mm), footer: context [
  #text(size: 7pt, fill: rgb("{ink}"))[EDIÇÃO {EDITION}] #h(1fr) #text(size: 7pt)[#counter(page).display()]
])
#set text(font: "DejaVu Sans", size: 11pt, lang: "pt", fill: rgb("{ink}"))
#set par(justify: false, leading: 0.55em)
#set heading(numbering: none)
#show heading.where(level: 1): it => {{
  pagebreak(weak: true)
  block(below: 6mm)[#text(font: {font}, size: 23pt, weight: "regular", it.body)]
}}
#show heading.where(level: 2): it => block(sticky: true, above: 4mm, below: 2mm)[#text(size: 12pt, weight: "bold", it.body)]
#page(width: 148mm, height: 222mm, margin: 0mm, footer: none)[#image("cover.png", width: 100%, height: 100%)]
#pagebreak(weak: true)
#heading(level: 1)[Nesta edição]
#text(size: 11pt)[{book['subtitle']}]
#v(4mm)
Texto e atividades originais do BrandOS. {cover_note}
#v(3mm)
{book['validation']}
#v(3mm)
O complemento digital inclui exportação de registros. Ele não sincroniza automaticamente entre aparelhos: guarde uma cópia se desejar transferir suas anotações.
#heading(level: 1, outlined: false)[Sumário]
#outline(title: none, depth: 1)
{{BODY}}
'''


def render_forms(book,dest):
    import fitz
    ink=tuple(int(book['theme']['ink'][i:i+2],16)/255 for i in (1,3,5))
    doc=fitz.open()
    def new(title,subtitle='Preencha e salve uma cópia deste PDF. Seus dados não são enviados.'):
        p=doc.new_page(width=595,height=842)
        p.draw_rect(fitz.Rect(0,0,595,16),color=ink,fill=ink)
        p.insert_textbox(fitz.Rect(42,38,553,100),title,fontname='helv',fontsize=20,color=ink)
        p.insert_textbox(fitz.Rect(42,102,553,128),subtitle,fontname='helv',fontsize=9,color=ink)
        p.insert_text((42,815),book['title'][:58]+' · Caderno preenchível',fontsize=8,color=ink)
        return p
    def field(p,key,label,y,height=60):
        p.insert_textbox(fitz.Rect(42,y,553,y+30),label,fontname='helv',fontsize=10,color=ink)
        w=fitz.Widget();w.field_name=key;w.field_label=label;w.field_type=fitz.PDF_WIDGET_TYPE_TEXT
        w.rect=fitz.Rect(42,y+30,553,y+30+height);w.text_font='Helv';w.text_fontsize=11
        w.border_color=ink;w.border_width=.6;w.fill_color=(.99,.985,.97)
        w.field_flags=fitz.PDF_TX_FIELD_IS_MULTILINE;p.add_widget(w)
        return y+height+48
    if book['kind']=='daily':
        for ch in [c for c in book['chapters'] if c.get('day')]:
            p=new(ch['title']);y=145
            questions=ch['fields']
            for i,q in enumerate(questions):y=field(p,f'day{ch["day"]}-q{i}',q,y,58 if len(questions)>=4 else 95)
    elif book['kind']=='household':
        for pageidx in range(2):
            p=new('Meu planejamento doméstico');y=140
            for i,task in enumerate(book['house_tasks'][pageidx*6:(pageidx+1)*6]):
                y=field(p,f'house-{pageidx}-{i}',task['label']+' — dia, responsável e observações',y,45)
    elif book['kind']=='crochet':
        p=new('Meu caderno de crochê');y=140
        for i,q in enumerate(['Fio, composição e agulha','Última volta e contagem','Dificuldade observada','Ajuste para a próxima tentativa']):y=field(p,f'craft-{i}',q,y,85)
        p=new('Registro das 13 voltas do cesto');y=140
        for i in range(13):
            expected=[6,12,18,24,30,36,36,36,36,36,36,36,36][i]
            label=f'Volta {i+1} · esperado: {expected} · contagem e observação'
            p.insert_textbox(fitz.Rect(42,y,553,y+18),label,fontname='helv',fontsize=9,color=ink)
            w=fitz.Widget();w.field_name=f'round-{i+1}';w.field_label=label;w.field_type=fitz.PDF_WIDGET_TYPE_TEXT
            w.rect=fitz.Rect(42,y+18,553,y+38);w.text_font='Helv';w.text_fontsize=10;w.border_color=ink;w.border_width=.6;p.add_widget(w)
            y+=46
    elif book['kind'] in ('care','education'):
        p=new('Perguntas e acordos de apoio','Use apenas o necessário. Evite nomes, documentos e informações íntimas de crianças.');y=140
        for i,label in enumerate(book['planner_fields']):y=field(p,f'plan-{i}',label,y,86)
        p=new('Revisão de uma situação','Registro para conversar com a equipe. Não faz avaliação, diagnóstico ou monitoramento.');y=140
        for i,label in enumerate(['Situação concreta e pergunta pendente','O que a criança comunicou ou o que precisamos perguntar à equipe','Acordo, pessoa responsável e próximo encontro','O que precisa mudar ou receber ajuda profissional']):y=field(p,f'review-{i}',label,y,86)
    else:
        p=new('Meu cardápio da semana');y=135
        for i,name in enumerate(['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo']):y=field(p,f'meal-{i}',name+' — refeições e preparos previstos',y,33)
        p=new('Compras e teste de preparo');y=140
        for i,(label,height) in enumerate([('Ingredientes que preciso comprar',180),('Receita, equipamento, tempo e rendimento observados',130),('O que ajustaria no próximo preparo',100)]):y=field(p,f'food-{i}',label,y,height)
    doc.set_metadata({'title':book['title']+' — Caderno preenchível','author':'BrandOS'})
    doc.save(dest,deflate=True);doc.close()


def build_one(slug):
    book=json.loads((SOURCE_ROOT/slug/'book.json').read_text())
    dest=OUT/slug;dest.mkdir(parents=True,exist_ok=True)
    if slug=='rotina21':shutil.copy2(ROOT/'.data/artifacts/covers/rotina-blindada-capa-final.png',dest/'cover.png')
    if not (dest/'cover.png').is_file():raise RuntimeError('Missing native cover '+slug)
    markdown=book_markdown(book)
    (SOURCE_ROOT/slug/'MANUSCRITO.md').write_text(markdown)
    (dest/'manuscrito.md').write_text(markdown)
    run(['pandoc',dest/'manuscrito.md','--to=typst','--output',dest/'body.typ'])
    (dest/'ebook.typ').write_text(typst_template(book).replace('{BODY}',layout_body((dest/'body.typ').read_text(),book)))
    run([TYPST,'compile','--root',ROOT,'--font-path',FONTDIR,dest/'ebook.typ',dest/'ebook.pdf'])
    for fmt,ext in [('epub3','epub'),('docx','docx')]:
        args=['pandoc',dest/'manuscrito.md','--standalone','--toc','--toc-depth=1','--to',fmt,'--output',dest/f'ebook.{ext}']
        if ext=='epub':args+=['--epub-cover-image',dest/'cover.png','--css',ROOT/'templates/collection/epub.css']
        run(args)
    check=run(['java','-jar',CHECK,dest/'ebook.epub','--json',dest/'epubcheck.json'])
    render_forms(book,dest/'caderno-preenchivel.pdf')
    for ch in book['chapters']:
        ch['html']=run(['pandoc','--from=markdown','--to=html5'],input=ch['body']).stdout
    (dest/'book-data.json').write_text(json.dumps(book,ensure_ascii=False,indent=2))
    app=(ROOT/'templates/collection/app.html').read_text().replace('{{EDITION}}',EDITION).replace('{{BOOK_TITLE}}',html.escape(book['title'])).replace('{{BOOK_DATA}}',json.dumps(book,ensure_ascii=False).replace('</','<\\/'))
    (dest/'index.html').write_text(app)
    summary={'slug':slug,'title':book['title'],'chapters':len(book['chapters']),'words':sum(len(re.findall(r'\S+',c['body'])) for c in book['chapters']),'validation':book['validation'],'theme':book['theme']}
    (dest/'release.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    return summary


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    shared=OUT/'shared';shared.mkdir(exist_ok=True)
    for name in ['app.js','app.css']:shutil.copy2(ROOT/'templates/collection'/name,shared/name)
    shutil.copy2(FONTDIR/'Fraunces-Regular.ttf',shared/'Fraunces.ttf');shutil.copy2(FONTDIR/'OFL-Fraunces.txt',shared/'OFL-Fraunces.txt')
    shutil.copy2('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',shared/'DejaVuSans.ttf')
    shutil.copy2('/usr/share/doc/fonts-dejavu-core/copyright',shared/'LICENSE-DejaVu.txt')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:books=list(ex.map(build_one,SLUGS))
    cards=''.join(f'''<article><img src="{b['slug']}/cover.png" alt="Capa de {html.escape(b['title'])}" loading="lazy"><div><h2>{html.escape(b['title'])}</h2><p>{b['chapters']} seções · {b['words']} palavras de conteúdo</p><p><a href="{b['slug']}/index.html">Abrir livro e atividades</a></p><p><a href="{b['slug']}/ebook.pdf">PDF</a> · <a href="{b['slug']}/ebook.epub">EPUB</a> · <a href="{b['slug']}/ebook.docx">Word</a> · <a href="{b['slug']}/caderno-preenchivel.pdf">PDF preenchível</a></p></div></article>''' for b in books)
    (OUT/'index.html').write_text('''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>BrandOS — Coleção editorial</title><link rel="stylesheet" href="shared/app.css"><body class="library"><header><p class="eyebrow">BRANDOS · COLEÇÃO 1.0</p><h1>Cinco projetos.<br>Um lugar para começar.</h1><p>Livros completos em primeira edição e atividades que você pode usar neste navegador.</p><p>As receitas e o molde de crochê aguardam execução e revisão prática. Os demais materiais também precisam de leitura com o público antes de alegações de eficácia.</p></header><main class="library-grid">'''+cards+'''</main><footer>Pacote local. Sem compra, envio de e-mail ou sincronização de registros conectados.</footer></body></html>''')
    library=OUT/'index.html'
    library.write_text(library.read_text().replace('COLEÇÃO 1.0',f'COLEÇÃO {EDITION}').replace('Cinco projetos.',f'{len(books)} livros.').replace('Livros completos em primeira edição','Livros e guias educativos em edição de revisão').replace('As receitas e o molde de crochê aguardam execução e revisão prática.','Os guias infantis aguardam revisão especializada. As receitas e o molde de crochê aguardam execução e revisão prática.'))
    (OUT/'manifest.json').write_text(json.dumps({'edition':EDITION,'books':books,'hosting':'local/offline','commercially_validated':False,'clinical_review_completed':False},ensure_ascii=False,indent=2))
    (OUT/'LEIA-ME.txt').write_text('''COLEÇÃO BRANDOS — EDIÇÃO 1.0

Abra index.html para acessar os cinco livros e complementos. Se seu navegador restringir arquivos locais, execute: python -m http.server 8090 --bind 127.0.0.1 --directory CAMINHO_DESTA_PASTA
Depois abra http://127.0.0.1:8090 .

Cada produto tem PDF, EPUB, DOCX, capa, manuscrito editável e caderno PDF preenchível. Os mini-sites armazenam registros neste navegador, com exportação/importação. Não há acesso pago, identidade entre aparelhos ou sincronização automática nesta edição local.

ESTADO: conteúdo desenvolvido, arquivos gerados e verificados tecnicamente. Crochê exige executar o cesto e testar com iniciante. Receitas exigem teste em cozinha. Devocional é cristão geral e usa referências sem reproduzir tradução bíblica. Testes com público e validação comercial ainda não aconteceram.

Não publique este diretório inteiro como área pública de compradores: ele contém os livros completos. Para vender, implementar autenticação, direitos por produto, arquivos privados, checkout e e-mail. O plano de produção consta no repositório em docs/LAUNCH_ROADMAP.md.

As ilustrações de capa são geradas por IA e não documentam resultados físicos. Fontes locais têm licenças preservadas em shared/. A geração destes livros não incluiu vídeos ou áudios, e eles não fazem parte desta entrega.
''')
    readme=OUT/'LEIA-ME.txt'
    readme.write_text(readme.read_text().replace('EDIÇÃO 1.0',f'EDIÇÃO {EDITION}').replace('os cinco livros','os livros').replace('ESTADO:','GUIAS INFANTIS: revisão por pediatra e por profissionais de desenvolvimento infantil/educação inclusiva pendente. Material educativo, sem diagnóstico, prescrição ou validação clínica. Registros locais não são criptografados: não insira documentos, laudos, dados de identificação ou informações íntimas de crianças.\n\nESTADO:'))
    print(json.dumps(books,ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--edition',default='1.0')
    parser.add_argument('--source-root',type=Path,default=SOURCE_ROOT)
    parser.add_argument('--output',type=Path,default=OUT)
    parser.add_argument('--slugs',nargs='+',default=SLUGS)
    args=parser.parse_args()
    EDITION=args.edition;SOURCE_ROOT=args.source_root.resolve();OUT=args.output.resolve();SLUGS=args.slugs
    main()
