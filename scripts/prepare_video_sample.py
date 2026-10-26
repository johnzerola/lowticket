"""Prepara uma cópia nova do template; não sobrescreve composições existentes."""
import hashlib,json,shutil,sys,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 target=ROOT/(sys.argv[1] if len(sys.argv)>1 else '.data/video/rotina21-new')
 if target.exists():raise SystemExit('Destino existe. Escolha outra pasta para preservar o trabalho.')
 source=ROOT/'templates/video/rotina21';assets=json.loads((source/'assets.lock.json').read_text())
 shutil.copytree(source,target);(target/'assets').mkdir(exist_ok=True)
 with urllib.request.urlopen(assets['gsap']['url'],timeout=25) as r:body=r.read()
 if hashlib.sha256(body).hexdigest()!=assets['gsap']['sha256']:raise SystemExit('Hash GSAP diferente do fixado; arquivo não instalado.')
 (target/'assets/gsap.min.js').write_bytes(body)
 shutil.copy2(assets['font']['system_source'],target/'assets/DejaVuSans.ttf')
 shutil.copy2(assets['font']['license_source'],target/'assets/LICENSE-DejaVu.txt')
 (target/'assets/GSAP-SOURCE.txt').write_text(assets['gsap']['url']+'\n'+assets['gsap']['license_url']+'\n')
 (target/'hyperframes.json').write_text(json.dumps({'paths':{'blocks':'compositions','components':'compositions/components','assets':'assets'},'media':{'autoProxy':True}},indent=2))
 print('Prepared',target)
if __name__=='__main__':main()
