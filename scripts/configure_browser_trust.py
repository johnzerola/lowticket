"""Configuração NSS aditiva autorizada; preserva TLS e certificados existentes.
Executar com acesso normal ao NSS do usuário. Não importa certificados da rede.
"""
import hashlib
import ssl
import subprocess
from pathlib import Path

CERT=Path('/usr/local/share/ca-certificates/environment-proxy-ca.crt')
FINGERPRINT='c71b4d1e9d7775c538c688ab10cea9ce417d7312e89838f9d15ff73256cd7fc3'

def configure():
    digest=hashlib.sha256(ssl.PEM_cert_to_DER_cert(CERT.read_text())).hexdigest()
    if digest != FINGERPRINT:
        raise RuntimeError('CA do ambiente mudou: conferir procedência antes de importar.')
    database=Path.home()/'.local/share/pki/nssdb'
    if not (database/'cert9.db').exists():
        if database.exists() and any(database.iterdir()):
            raise RuntimeError('Banco NSS existente não reconhecido; não sobrescrever.')
        database.mkdir(parents=True,exist_ok=True)
        subprocess.run(['certutil','-N','-d',f'sql:{database}','--empty-password'],check=True)
    subprocess.run(['certutil','-A','-d',f'sql:{database}','-n','BrandOS-environment-proxy-ca','-t','C,,','-i',str(CERT)],check=True)
    print('CA do ambiente configurada no NSS moderno; nenhuma verificação TLS desativada.')

if __name__=='__main__':configure()
