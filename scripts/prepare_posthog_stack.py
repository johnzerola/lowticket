"""Prepare the pinned PostHog hobby recipe for review, without pulling or starting it."""
import json
import secrets
import shutil
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    record=next(x for x in json.loads((ROOT/'tooling/requested-stack-sources.lock.json').read_text())['sources'] if x['repository']=='PostHog/posthog')
    source=ROOT/record['source_path'];dest=ROOT/'.data/stack/posthog';dest.mkdir(parents=True,exist_ok=True)
    for name in ['docker-compose.base.yml','docker-compose.hobby.yml','.env.services']:shutil.copy2(source/name,dest/name)
    link=dest/'posthog'
    if not link.exists():link.symlink_to(source,target_is_directory=True)
    (dest/'compose').mkdir(exist_ok=True);(dest/'share').mkdir(exist_ok=True)
    scripts={'start':'#!/bin/bash\nset -e\n./compose/wait\n./bin/migrate\n./bin/docker-server\n','temporal-django-worker':'#!/bin/bash\nexec ./bin/temporal-django-worker\n','wait':'''#!/usr/bin/env python3
import socket,time
for host,port in [('clickhouse',9000),('db',5432)]:
 for attempt in range(120):
  try:
   with socket.create_connection((host,port),timeout=2):break
  except OSError:time.sleep(2)
 else:raise SystemExit('Dependency not ready: '+host)
'''}
    for name,text in scripts.items():p=dest/'compose'/name;p.write_text(text);p.chmod(0o700)
    env=dest/'.env'
    if not env.exists():
        values={'DOMAIN':'127.0.0.1','TLS_BLOCK':'','REGISTRY_URL':'posthog/posthog','POSTHOG_APP_TAG':record['commit'],'POSTHOG_NODE_TAG':record['commit'],'POSTHOG_SECRET':secrets.token_hex(32),'ENCRYPTION_SALT_KEYS':secrets.token_hex(16),'INTERNAL_REQUEST_TOKEN':secrets.token_hex(32),'BROWSERLESS_SECRET':secrets.token_hex(32),'OPENAI_API_KEY':'','ANTHROPIC_API_KEY':''}
        env.write_text(''.join(k+'='+v+'\n' for k,v in values.items()));env.chmod(0o600)
    result=subprocess.run(['docker','compose','--env-file',str(env),'-f',str(dest/'docker-compose.hobby.yml'),'config','--format','json'],capture_output=True,text=True,check=True,timeout=30)
    config=json.loads(result.stdout);config['name']='brandos-posthog'
    for name,service in config['services'].items():
        service.pop('container_name',None);service['restart']='no'
        if name=='proxy':
            service['ports']=[{'target':80,'published':'8380','host_ip':'127.0.0.1','protocol':'tcp'}];service.setdefault('environment',{}).update(CADDY_HOST='http://:80',CADDY_TLS_BLOCK='')
        else:service.pop('ports',None)
        for key in ['SITE_URL','OBJECT_STORAGE_PUBLIC_ENDPOINT']:
            if key in service.get('environment',{}):service['environment'][key]='http://127.0.0.1:8380'
        for key in ['OPENAI_API_KEY','ANTHROPIC_API_KEY']:
            if key in service.get('environment',{}):service['environment'][key]=''
    private=dest/'resolved-private.json';private.write_text(json.dumps(config,indent=2)+'\n');private.chmod(0o600)
    print(json.dumps({'services':len(config['services']),'configuration_prepared':True,'images_pulled':False,'runtime_started':False,'GeoIP_and_runtime_validation':'pending'}))

if __name__=='__main__':main()
