"""Diagrama a amostra existente em HTML, sem substituir a versão anterior."""
import json,re,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 out=ROOT/'.data/artifacts/rotina21-editorial';(out/'assets').mkdir(parents=True,exist_ok=True)
 source=next(p for p in (ROOT/'.data/vendor').glob('undercasetype--Fraunces-*') if p.is_dir())
 shutil.copy2(source/'fonts/ttf/Fraunces72pt-Regular.ttf',out/'assets/Fraunces-Regular.ttf');shutil.copy2(source/'OFL.txt',out/'assets/OFL-Fraunces.txt')
 shutil.copy2('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',out/'assets/DejaVuSans.ttf');shutil.copy2('/usr/share/doc/fonts-dejavu-core/copyright',out/'assets/LICENSE-DejaVu.txt')
 body=subprocess.check_output(['pandoc',str(ROOT/'products/rotina21/AMOSTRA.md'),'--to=html5','--section-divs'],text=True,timeout=30)
 body=re.sub(r'_{3,}','',body)
 template=(ROOT/'templates/ebook/editorial.html').read_text();(out/'rotina21-editorial.html').write_text(template.replace('{{CONTENT}}',body))
 (out/'build.json').write_text(json.dumps({'stage':'editorial_sample','source':'products/rotina21/AMOSTRA.md','new_manuscript':False,'fonts':['Fraunces72pt-Regular','DejaVuSans'],'pdf_generated':False},indent=2));print('Editorial HTML and licensed fonts prepared:',out)
if __name__=='__main__':main()
