"""Fetch complete, commit-pinned source trees for the user's selected stack."""
import concurrent.futures
import json
import urllib.request
from pathlib import Path
from scripts.download_factory_sources import download, ROOT as VENDOR

ROOT=Path(__file__).resolve().parents[1]
REPOSITORIES=[
    'luckrnx09/abook','typst/typst','jgm/pandoc','pbakaus/impeccable',
    'coreyhaines31/marketingskills','mikiarlo3/ai-copywriter',
    'giladenterprises/neuro-marketing-skill','MADEVAL/MindFluence',
    'budaykumar754/behavioral-economics-ux','lppucci/brandy','withastro/astro',
    'Shaisolaris/funnel-launchpad','gntrs/swipefile','sergebulaev/instagram-skills',
    'AutomateLab-tech/publishing-skills','heygen-com/hyperframes','gitroomhq/postiz-app',
    'mautic/mautic','n8n-io/n8n','PostHog/posthog','growthbook/growthbook',
]

def get_json(url):
    req=urllib.request.Request(url,headers={'User-Agent':'BrandOS setup','Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req,timeout=40) as response:return json.load(response)

def main():
    existing={};locked={}
    for lock in sorted((ROOT/'tooling').glob('*sources.lock.json')):
        for item in json.loads(lock.read_text()).get('sources',[]):
            if item.get('commit'):locked[item['repository'].lower()]=item
            if item.get('status')=='downloaded' and (ROOT/item['source_path']).is_dir():
                existing[item['repository'].lower()]=item
    VENDOR.mkdir(parents=True,exist_ok=True)
    def fetch(repo):
        if repo.lower() in existing:record=dict(existing[repo.lower()],reused_existing_snapshot=True)
        else:
            try:
                if repo.lower() in locked:commit=locked[repo.lower()]['commit']
                else:
                    meta=get_json('https://api.github.com/repos/'+repo)
                    commit=get_json('https://api.github.com/repos/'+repo+'/commits/'+meta['default_branch'])['sha']
                record=download({'repository':repo,'commit':commit})
            except Exception as exc:record={'repository':repo,'status':'failed','error':str(exc)}
        record['use_policy']='reference_only_pending_license' if repo=='lppucci/brandy' else 'review_license_before_reuse'
        return record
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:records=list(executor.map(fetch,REPOSITORIES))
    result={'schema_version':1,'note':'Complete commit trees, without git history, submodule contents or dependencies. Brandy retained only as an isolated reference, not installed as a skill.','sources':records}
    (ROOT/'tooling/requested-stack-sources.lock.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'downloaded':sum(x['status']=='downloaded' for x in records),'total':len(records),'failed':[x for x in records if x['status']!='downloaded']},ensure_ascii=False),flush=True)
    if any(x['status']!='downloaded' for x in records):raise SystemExit(1)

if __name__=='__main__':main()
