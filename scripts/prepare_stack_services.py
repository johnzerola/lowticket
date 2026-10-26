"""Prepare isolated local Compose profiles; no publication or provider credentials."""
import json
import os
import secrets
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    state=ROOT/'.data/stack';state.mkdir(parents=True,exist_ok=True)
    secretfile=state/'runtime.env'
    if not secretfile.exists():
        values={k:secrets.token_hex(24) for k in ['N8N_KEY','MONGO_PASSWORD','GB_JWT','MYSQL_ROOT_PASSWORD','MYSQL_PASSWORD','POSTIZ_DB_PASSWORD','POSTIZ_JWT','POSTHOG_SECRET','POSTHOG_ENCRYPTION_SALT']}
        secretfile.write_text(''.join(k+'='+v+'\n' for k,v in values.items()));secretfile.chmod(0o600)
    def service(image,profile,**extra):
        return dict(image=image,profiles=[profile],restart='no',logging={'driver':'json-file','options':{'max-size':'5m','max-file':'2'}},**extra)
    services={
      'n8n':service('docker.n8n.io/n8nio/n8n:2.44.6','automation',ports=['127.0.0.1:8310:5678'],volumes=['n8n-data:/home/node/.n8n'],environment={'N8N_HOST':'127.0.0.1','N8N_PORT':'5678','N8N_PROTOCOL':'http','N8N_EDITOR_BASE_URL':'http://127.0.0.1:8310','WEBHOOK_URL':'http://127.0.0.1:8310/','N8N_SECURE_COOKIE':'false','N8N_ENCRYPTION_KEY':'${N8N_KEY}','N8N_DIAGNOSTICS_ENABLED':'false','N8N_VERSION_NOTIFICATIONS_ENABLED':'false','N8N_PERSONALIZATION_ENABLED':'false','N8N_TEMPLATES_ENABLED':'false','GENERIC_TIMEZONE':'America/Sao_Paulo','TZ':'America/Sao_Paulo'}),
      'mongo':service('mongo:7.0','experiments',volumes=['mongo-data:/data/db'],environment={'MONGO_INITDB_ROOT_USERNAME':'brandos','MONGO_INITDB_ROOT_PASSWORD':'${MONGO_PASSWORD}'}),
      'growthbook':service('growthbook/growthbook@sha256:be1af67cb48feb76953214847716805b6bed4c9b43b5b08b834ebd29d4a6bbf8','experiments',ports=['127.0.0.1:8320:3000','127.0.0.1:8321:3100'],volumes=['growthbook-uploads:/usr/local/src/app/packages/back-end/uploads'],depends_on=['mongo'],environment={'MONGODB_URI':'mongodb://brandos:${MONGO_PASSWORD}@mongo:27017/growthbook?authSource=admin','JWT_SECRET':'${GB_JWT}','APP_ORIGIN':'http://127.0.0.1:8320','API_HOST':'http://127.0.0.1:8321','DISABLE_TELEMETRY':'true'}),
      'mysql':service('mysql:8.4','email',volumes=['mysql-data:/var/lib/mysql'],environment={'MYSQL_ROOT_PASSWORD':'${MYSQL_ROOT_PASSWORD}','MYSQL_DATABASE':'mautic','MYSQL_USER':'mautic','MYSQL_PASSWORD':'${MYSQL_PASSWORD}'},healthcheck={'test':['CMD-SHELL','mysqladmin ping -h 127.0.0.1 --silent'],'interval':'10s','timeout':'5s','retries':20}),
      'mautic':service('mautic/mautic@sha256:02b53787b0ba437216ea0c5d7ed121a4e418041ae0617d5d115ca3f0ab987b74','email',ports=['127.0.0.1:8330:80'],volumes=['mautic-config:/var/www/html/config','mautic-logs:/var/www/html/var/logs','mautic-files:/var/www/html/docroot/media/files','mautic-images:/var/www/html/docroot/media/images'],depends_on={'mysql':{'condition':'service_healthy'}},environment={'MAUTIC_DB_HOST':'mysql','MAUTIC_DB_PORT':'3306','MAUTIC_DB_DATABASE':'mautic','MAUTIC_DB_USER':'mautic','MAUTIC_DB_PASSWORD':'${MYSQL_PASSWORD}','MAUTIC_MESSENGER_DSN_EMAIL':'doctrine://default','MAUTIC_MESSENGER_DSN_HIT':'doctrine://default','DOCKER_MAUTIC_LOAD_TEST_DATA':'false','DOCKER_MAUTIC_RUN_MIGRATIONS':'true'}),
      'postiz-db':service('postgres:17-alpine','social',volumes=['postiz-db:/var/lib/postgresql/data'],environment={'POSTGRES_DB':'postiz','POSTGRES_USER':'postiz','POSTGRES_PASSWORD':'${POSTIZ_DB_PASSWORD}'},healthcheck={'test':['CMD-SHELL','pg_isready -U postiz -d postiz'],'interval':'5s','timeout':'3s','retries':20}),
      'postiz-redis':service('redis:7.2-alpine','social',volumes=['postiz-redis:/data']),
      'postiz-temporal':service('temporalio/auto-setup:1.28.1','social',depends_on={'postiz-db':{'condition':'service_healthy'}},environment={'DB':'postgres12','DB_PORT':'5432','POSTGRES_USER':'postiz','POSTGRES_PWD':'${POSTIZ_DB_PASSWORD}','POSTGRES_SEEDS':'postiz-db','ENABLE_ES':'false','TEMPORAL_NAMESPACE':'default'}),
      'postiz':service('ghcr.io/gitroomhq/postiz-app:latest','social',ports=['127.0.0.1:8340:5000'],volumes=['postiz-config:/config','postiz-uploads:/uploads'],depends_on=['postiz-db','postiz-redis','postiz-temporal'],environment={'MAIN_URL':'http://127.0.0.1:8340','FRONTEND_URL':'http://127.0.0.1:8340','NEXT_PUBLIC_BACKEND_URL':'http://127.0.0.1:8340/api','BACKEND_INTERNAL_URL':'http://localhost:3000','JWT_SECRET':'${POSTIZ_JWT}','DATABASE_URL':'postgresql://postiz:${POSTIZ_DB_PASSWORD}@postiz-db:5432/postiz','REDIS_URL':'redis://postiz-redis:6379','TEMPORAL_ADDRESS':'postiz-temporal:7233','IS_GENERAL':'true','DISABLE_REGISTRATION':'false','STORAGE_PROVIDER':'local','UPLOAD_DIRECTORY':'/uploads','NEXT_PUBLIC_UPLOAD_DIRECTORY':'/uploads','NX_ADD_PLUGINS':'false','OPENAI_API_KEY':'','FACEBOOK_APP_ID':'','FACEBOOK_APP_SECRET':'','STRIPE_SECRET_KEY':''}),
    }
    imagelock=ROOT/'tooling/requested-stack-images.lock.json'
    if imagelock.exists():
        pinned={x['requested']:x['pinned'] for x in json.loads(imagelock.read_text())['images'] if 'pinned' in x}
        for item in services.values():item['image']=pinned.get(item['image'],item['image'])
    volumes={mount.split(':')[0]:{} for s in services.values() for mount in s.get('volumes',[])}
    config=ROOT/'config/stack';config.mkdir(parents=True,exist_ok=True)
    (config/'compose.json').write_text(json.dumps({'name':'brandos-local','services':services,'volumes':volumes},indent=2)+'\n')
    (config/'abook-provider.env.example').write_text('# Configure somente quando desejar usar um provedor pago. Nunca salvar a chave neste exemplo.\nOPENAI_API_KEY=\nOPENAI_MODEL=\nOPENAI_BASE_URL=https://api.openai.com/v1\n')
    print(json.dumps({'profiles':['automation','experiments','email','social'],'secrets':'local file with mode 0600','services':len(services),'published_host':'127.0.0.1 only'}))

if __name__=='__main__':main()
