"""Resolve public image tags to digests without downloading image layers."""
import concurrent.futures
import datetime
import json
import urllib.parse
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def fetch(url,headers=None):
    request=urllib.request.Request(url,headers={'User-Agent':'BrandOS local setup',**(headers or {})})
    with urllib.request.urlopen(request,timeout=30) as response:return response.read(),response.headers

def resolve(reference):
    if '@sha256:' in reference:return {'requested':reference,'pinned':reference,'status':'already_pinned'}
    try:
        if reference.startswith('ghcr.io/'):
            repo,tag=reference[len('ghcr.io/'):].rsplit(':',1)
            raw,_=fetch('https://ghcr.io/token?'+urllib.parse.urlencode({'scope':'repository:'+repo+':pull'}));token=json.loads(raw)['token']
            _,headers=fetch('https://ghcr.io/v2/'+repo+'/manifests/'+tag,{'Authorization':'Bearer '+token,'Accept':'application/vnd.oci.image.index.v1+json,application/vnd.docker.distribution.manifest.list.v2+json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.v2+json'})
            digest=headers['Docker-Content-Digest'];pinned='ghcr.io/'+repo+'@'+digest
        else:
            name=reference.removeprefix('docker.n8n.io/');repo,tag=name.rsplit(':',1)
            repo=repo if '/' in repo else 'library/'+repo
            raw,_=fetch('https://hub.docker.com/v2/repositories/'+repo+'/tags/'+tag);data=json.loads(raw);digest=data['digest'];pinned=repo+'@'+digest
        if not digest.startswith('sha256:'):raise ValueError('Registry did not provide a SHA-256 digest')
        return {'requested':reference,'pinned':pinned,'status':'resolved'}
    except Exception as exc:return {'requested':reference,'status':'unresolved','error':str(exc)[:250]}

def main():
    configpath=ROOT/'config/stack/compose.json';config=json.loads(configpath.read_text());refs=sorted({s['image'] for s in config['services'].values()})
    lockpath=ROOT/'tooling/requested-stack-images.lock.json'
    previous=json.loads(lockpath.read_text()) if lockpath.exists() else {}
    by_requested={x['requested']:x for x in previous.get('images',[]) if 'pinned' in x}
    by_pinned={x['pinned']:x for x in previous.get('images',[]) if 'pinned' in x}
    def pinned_or_resolve(ref):
        found=by_requested.get(ref) or by_pinned.get(ref)
        return dict(found,reused_lock=True) if found else resolve(ref)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:images=list(executor.map(pinned_or_resolve,refs))
    resolved={x['requested']:x['pinned'] for x in images if 'pinned' in x}
    for service in config['services'].values():service['image']=resolved.get(service['image'],service['image'])
    configpath.write_text(json.dumps(config,indent=2)+'\n')
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    lock={'resolved_at':previous.get('resolved_at',now),'checked_at':now,'note':'Public registry metadata only. Existing digests reused without auto-updating tags. Images not necessarily downloaded or runtime-tested.','images':images}
    lockpath.write_text(json.dumps(lock,indent=2)+'\n')
    print(json.dumps({'resolved':len(resolved),'total':len(images),'unresolved':[x for x in images if x['status']=='unresolved']}))

if __name__=='__main__':main()
