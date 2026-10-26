"""Auditoria documental; não instala nem executa código dos candidatos."""
import concurrent.futures
import json
import subprocess
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPOS = ['paperclipai/paperclip','renatoasse/opensquad','withastro/astro','gitroomhq/postiz-app','umami-software/umami','KbWen/agent-virtual-office','Hiberius/competitor-ad-intelligence','thenavidm/facebook-ad-library-mcp-cli','sergebulaev/instagram-skills','AutomateLab-tech/publishing-skills','blader/humanizer','facebook/facebook-python-business-sdk']

def audit(repo):
    result = {'repository': repo, 'checked_at': datetime.now(timezone.utc).isoformat(), 'executed': False, 'files': {}}
    try:
        proc = subprocess.run(['git','ls-remote',f'https://github.com/{repo}.git','HEAD'],capture_output=True,text=True,timeout=25)
        if proc.returncode or not proc.stdout.strip():
            result['error'] = 'HEAD não obtido; sem instalação ou tentativa de contorno'
            return result
        sha = proc.stdout.split()[0]
        result['commit'] = sha
        for filename in ['README.md','LICENSE','package.json']:
            url = f'https://raw.githubusercontent.com/{repo}/{sha}/{filename}'
            try:
                with urllib.request.urlopen(url,timeout=15) as response:
                    text = response.read(90000).decode('utf-8','replace')
                    result['files'][filename] = {'url':url,'content':text}
            except Exception as error:
                result['files'][filename] = {'url':url,'error':str(error)}
    except Exception as error:
        result['error'] = str(error)
    return result

if __name__ == '__main__':
    output=Path('market_research/2026-10-21/repository_audit.json')
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        results=list(pool.map(audit,REPOS))
    output.write_text(json.dumps(results,ensure_ascii=False,indent=2))
    for result in results:
        print(result['repository'],result.get('commit',result.get('error')),[(k,'ok' if 'content' in v else 'indisponível') for k,v in result['files'].items()])
