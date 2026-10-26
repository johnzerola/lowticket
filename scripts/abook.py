"""Run the pinned abook CLI with local paths and explicit paid-provider opt-in."""
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PACKAGE=ROOT/'.data/tools/abook/node_modules/@luckrnx09/abook'

def main():
    args=sys.argv[1:] or ['--help']
    env=os.environ.copy()
    # Existing shell/provider credentials never silently activate generation.
    for key in ['OPENAI_API_KEY','OPENAI_MODEL','OPENAI_BASE_URL']:env.pop(key,None)
    provider=ROOT/'.data/stack/abook-provider.env'
    if args[0] in ('outline','run'):
        if os.environ.get('BRANDOS_ENABLE_PAID_MODELS')!='1' or not provider.is_file():
            raise SystemExit('Geração por API exige configuração explícita em .data/stack/abook-provider.env e BRANDOS_ENABLE_PAID_MODELS=1. Nenhuma chamada foi feita.')
        for line in provider.read_text().splitlines():
            if '=' in line and not line.lstrip().startswith('#'):
                key,value=line.split('=',1)
                if key in ('OPENAI_API_KEY','OPENAI_MODEL','OPENAI_BASE_URL'):env[key]=value.strip().strip('"\'')
        if not env.get('OPENAI_API_KEY') or not env.get('OPENAI_MODEL'):raise SystemExit('Faltam API key ou modelo; geração não iniciada.')
    else:
        # Upstream constructs a client even for --help/ls. This inert value only
        # satisfies that constructor; all network transports are blocked below.
        env.update(OPENAI_API_KEY='brandos-offline-no-api',OPENAI_MODEL='offline',OPENAI_BASE_URL='http://127.0.0.1:9/disabled',BRANDOS_ABOOK_OFFLINE='1')
    local=ROOT/'.data/abook';local.mkdir(parents=True,exist_ok=True);env['BRANDOS_ABOOK_HOME']=str(local)
    if not (PACKAGE/'dist/index.js').is_file():raise SystemExit('Instale tooling/abook/package-lock.json no runtime local primeiro.')
    raise SystemExit(subprocess.call(['node','--require',str(ROOT/'scripts/abook_paths.cjs'),str(PACKAGE/'dist/index.js'),*args],cwd=PACKAGE,env=env))

if __name__=='__main__':main()
