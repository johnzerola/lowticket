"""Package only release assets, excluding QA fixtures and synthetic user records."""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'.data/artifacts/collection-v1'
DEST=ROOT/'.data/artifacts'
VERSION='v1'


def write_zip(path,files):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
        for file,name in files:archive.write(file,name)
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        assert all(not name.startswith('/') and '..' not in Path(name).parts for name in archive.namelist())
    return {'path':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    manifest=json.loads((SOURCE/'manifest.json').read_text())
    files=[(p,'brandos-colecao-'+VERSION+'/'+str(p.relative_to(SOURCE))) for p in SOURCE.rglob('*') if p.is_file()]
    report={'complete':write_zip(DEST/('brandos-colecao-'+VERSION+'.zip'),files),'products':[]}
    for book in manifest['books']:
        slug=book['slug'];folder=SOURCE/slug
        files=[(p,str(p.relative_to(SOURCE))) for p in folder.rglob('*') if p.is_file()]
        files += [(p,str(p.relative_to(SOURCE))) for p in (SOURCE/'shared').rglob('*') if p.is_file()]
        files.append((SOURCE/'LEIA-ME.txt','LEIA-ME.txt'))
        start=ROOT/('.data/qa/collection-'+VERSION)/(slug+'-package-index.html');start.parent.mkdir(parents=True,exist_ok=True)
        start.write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{book["title"]}</title><link rel="stylesheet" href="shared/app.css"><body class="library"><header><p class="eyebrow">BRANDOS · EDIÇÃO 1.0</p><h1>{book["title"]}</h1><p><a href="{slug}/index.html">Abrir o livro e as atividades</a></p><p><a href="{slug}/ebook.pdf">PDF</a> · <a href="{slug}/ebook.epub">EPUB</a> · <a href="{slug}/ebook.docx">Word</a> · <a href="{slug}/caderno-preenchivel.pdf">Caderno preenchível</a></p></header></body></html>')
        files.append((start,'index.html'))
        start.write_text(start.read_text().replace('EDIÇÃO 1.0','EDIÇÃO '+manifest['edition']))
        result=write_zip(DEST/(slug+'-pacote-'+VERSION+'.zip'),files);result['slug']=slug;report['products'].append(result)
    (DEST/('collection-packages'+('' if VERSION=='v1' else '-'+VERSION)+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=SOURCE)
    parser.add_argument('--version',default=VERSION)
    args=parser.parse_args();SOURCE=args.source.resolve();VERSION=args.version
    main()
