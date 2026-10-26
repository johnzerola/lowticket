"""Start/import/execute local n8n without changing HOME or inheriting provider keys."""
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    env=os.environ.copy()
    for key in list(env):
        if key.startswith(('OPENAI_','ANTHROPIC_','N8N_LICENSE_')):env.pop(key,None)
    secrets={}
    for line in (ROOT/'.data/stack/runtime.env').read_text().splitlines():
        if '=' in line:
            key,value=line.split('=',1);secrets[key]=value
    userfolder=ROOT/'.data/stack/n8n';userfolder.mkdir(parents=True,exist_ok=True)
    env.update(N8N_USER_FOLDER=str(userfolder),N8N_HOST='127.0.0.1',N8N_LISTEN_ADDRESS='127.0.0.1',N8N_PORT='8310',N8N_PROTOCOL='http',N8N_EDITOR_BASE_URL='http://127.0.0.1:8310',WEBHOOK_URL='http://127.0.0.1:8310/',N8N_SECURE_COOKIE='false',N8N_ENCRYPTION_KEY=secrets['N8N_KEY'],N8N_DIAGNOSTICS_ENABLED='false',N8N_VERSION_NOTIFICATIONS_ENABLED='false',N8N_TEMPLATES_ENABLED='false',N8N_PERSONALIZATION_ENABLED='false',N8N_LOG_LEVEL='warn',N8N_RUNNERS_ENABLED='false',N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS='true',GENERIC_TIMEZONE='America/Sao_Paulo',TZ='America/Sao_Paulo')
    cli=ROOT/'.data/tools/n8n/node_modules/.bin/n8n'
    raise SystemExit(subprocess.call([str(cli),*(sys.argv[1:] or ['start'])],cwd=ROOT,env=env))

if __name__=='__main__':main()
