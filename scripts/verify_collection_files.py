"""Validate all release files, all PDF text bounds, form persistence and EPUB reports."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path
import fitz
from scripts.check_color_palette import contrast

ROOT=Path(__file__).resolve().parents[1]
RELEASE=ROOT/'.data/artifacts/collection-v1'
OUT=ROOT/'.data/qa/collection-v1'
SOURCE_ROOT=ROOT/'products'


def main():
    OUT.mkdir(parents=True,exist_ok=True);reports=[]
    for item in json.loads((RELEASE/'manifest.json').read_text())['books']:
        slug=item['slug'];folder=RELEASE/slug;book=json.loads((SOURCE_ROOT/slug/'book.json').read_text())
        report={'slug':slug,'word_count':item['words'],'chapters':len(book['chapters'])}
        assert len(book['chapters'])>=12
        assert all(len(ch['body'].split())>=55 for ch in book['chapters'])
        if book['kind']=='daily':assert [ch['day'] for ch in book['chapters'] if ch.get('day')]==list(range(1,22))
        if book['kind']=='recipes':
            assert len(book['recipes'])==20
            assert all(len(r['steps'])>=4 and r['ingredients'] for r in book['recipes'])
        report['contrast_ink_paper']=contrast(book['theme']['ink'],book['theme']['paper']);assert report['contrast_ink_paper']>=4.5
        doc=fitz.open(folder/'ebook.pdf');bounds=[];blank=[];lowtext=[]
        report['pdf_pages']=len(doc)
        thumbs=OUT/slug;thumbs.mkdir(exist_ok=True)
        for i,p in enumerate(doc):
            text=p.get_text().strip()
            if i>0 and not text:blank.append(i+1)
            if i>0 and len(text)<160:lowtext.append({'page':i+1,'chars':len(text),'text':text})
            for block in p.get_text('dict')['blocks']:
                if block['type']!=0:continue
                for line in block['lines']:
                    for span in line['spans']:
                        r=fitz.Rect(span['bbox'])
                        if r.x0<-.5 or r.y0<-.5 or r.x1>p.rect.width+.5 or r.y1>p.rect.height+.5:bounds.append({'page':i+1,'text':span['text'],'rect':list(r)})
            p.get_pixmap(matrix=fitz.Matrix(.7,.7)).save(thumbs/f'page-{i+1:03}.png')
        report['blank_interior_pages']=blank;report['text_outside_page']=bounds;report['low_text_pages']=lowtext
        assert not blank and not bounds
        # Readable, sizeable samples in addition to contact sheets.
        sample=min(4,len(doc)-1);doc[sample].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(thumbs/'interior-detail.png')
        doc.close()
        forms=fitz.open(folder/'caderno-preenchivel.pdf');names=[];form_bounds=[]
        for i,page in enumerate(forms):
            for w in page.widgets() or []:
                names.append(w.field_name)
                if not page.rect.contains(w.rect):form_bounds.append({'page':i+1,'name':w.field_name})
        assert names and len(names)==len(set(names)) and not form_bounds
        page=forms[0];widget=next(page.widgets());widget.field_value='Registro de teste: João e ação.';widget.update()
        testfile=thumbs/'form-test.pdf';forms.save(testfile);forms.close()
        saved=fitz.open(testfile);first=saved[0];assert next(first.widgets()).field_value=='Registro de teste: João e ação.';saved.close()
        report['form_fields']=len(names);report['form_fields_in_bounds']=True;report['form_roundtrip_accented_text']=True
        with zipfile.ZipFile(folder/'ebook.docx') as z:assert 'word/document.xml' in z.namelist()
        with zipfile.ZipFile(folder/'ebook.epub') as z:
            assert z.read('mimetype')==b'application/epub+zip';assert 'META-INF/container.xml' in z.namelist()
        check=json.loads((folder/'epubcheck.json').read_text())
        errors=[m for m in check.get('messages',[]) if m.get('severity') in ['ERROR','FATAL']]
        assert not errors;report['epub_errors']=len(errors)
        report['cover_sha256']=hashlib.sha256((folder/'cover.png').read_bytes()).hexdigest()
        for ext in ['pdf','epub','docx']:assert (folder/f'ebook.{ext}').stat().st_size>1000
        (folder/'file-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
        # Every page will be visible in a bounded-size contact sheet, without editing its rendered image.
        for start in range(0,report['pdf_pages'],12):
            cards=''.join(f'<figure><img src="page-{i+1:03}.png"><figcaption>Página {i+1}</figcaption></figure>' for i in range(start,min(start+12,report['pdf_pages'])))
            (thumbs/f'sheet-{start//12+1}.html').write_text('<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#ddd;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:10px;font:12px sans-serif}figure{margin:0;background:white;text-align:center}img{width:100%;height:410px;object-fit:contain}figcaption{padding:6px}</style>'+cards)
        reports.append(report)
    result={'books':reports,'pdf_pages_total':sum(r['pdf_pages'] for r in reports),'form_fields_total':sum(r['form_fields'] for r in reports),'scope':'File integrity, EPUBCheck result, all-page text bounds and form roundtrip. Human/physical validation remains separate.'}
    (OUT/'files-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps({'pdf_pages':result['pdf_pages_total'],'forms':result['form_fields_total'],'books':len(reports),'low_text_pages':sum(len(r['low_text_pages']) for r in reports)}))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--release',type=Path,default=RELEASE)
    parser.add_argument('--source-root',type=Path,default=SOURCE_ROOT)
    parser.add_argument('--out',type=Path,default=OUT)
    args=parser.parse_args();RELEASE=args.release.resolve();SOURCE_ROOT=args.source_root.resolve();OUT=args.out.resolve()
    main()
