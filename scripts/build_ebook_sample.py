"""Exporta a amostra original em EPUB e HTML usando Pandoc instalado."""
import json,subprocess,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 out=ROOT/'.data/artifacts/rotina21';out.mkdir(parents=True,exist_ok=True)
 source=ROOT/'products/rotina21/AMOSTRA.md'
 version=subprocess.check_output(['pandoc','--version'],text=True).splitlines()[0]
 for kind,name in [('epub3','rotina21-amostra.epub'),('html5','rotina21-amostra.html')]:
  command=['pandoc',str(source),'--standalone','--toc','--to',kind,'--output',str(out/name)]
  subprocess.run(command,check=True,timeout=40)
 with zipfile.ZipFile(out/'rotina21-amostra.epub') as archive:
  assert archive.read('mimetype')==b'application/epub+zip'
  assert 'META-INF/container.xml' in archive.namelist()
 report={'builder':version,'stage':'sample_not_for_sale','source':str(source.relative_to(ROOT)),'files':{f.name:f.stat().st_size for f in out.iterdir() if f.suffix in ['.epub','.html']}}
 (out/'build.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
