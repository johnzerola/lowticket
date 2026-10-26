import sys,json,concurrent.futures
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.audit_factory_stack import audit
from scripts.download_factory_sources import download,ROOT
repos=['paperclipai/paperclip','pbakaus/impeccable','nextlevelbuilder/ui-ux-pro-max-skill','penpot/penpot-mcp','ChromeDevTools/chrome-devtools-mcp','undercasetype/Fraunces']
p=Path('market_research/2026-10-21/design_orchestration')
p.mkdir(parents=True,exist_ok=True)
ROOT.mkdir(parents=True,exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:rows=list(pool.map(audit,repos))
(p/'repository_audit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
for r in rows:print(r['repository'],r.get('commit',r.get('error')),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:sources=list(pool.map(download,[r for r in rows if r.get('commit')]))
Path('tooling/design-sources.lock.json').write_text(json.dumps({'schema_version':1,'sources':sources},ensure_ascii=False,indent=2))
