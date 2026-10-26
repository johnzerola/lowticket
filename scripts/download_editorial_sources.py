"""Download selected complete sources; large alternative applications remain documented."""
import concurrent.futures,json
from pathlib import Path
from scripts.download_factory_sources import download,ROOT
BASE=Path("market_research/2026-10-21/editorial_additions")
REFERENCE_ONLY={"fontsource/fontsource","GraphiteEditor/Graphite","ONLYOFFICE/DocumentServer","languagetool-org/languagetool","lucide-icons/lucide","mermaid-js/mermaid","penpot/penpot"}
if __name__=="__main__":
 existing={}
 for lock in Path("tooling").glob("*-sources.lock.json"):
  if lock.name=="editorial-sources.lock.json":continue
  for r in json.loads(lock.read_text()).get("sources",[]):
   if r.get("status")=="downloaded":existing[r["repository"]]=r
 rows=json.loads((BASE/"repository_audit.json").read_text());results=[];pending=[]
 for row in rows:
  repo=row["repository"]
  if repo in existing:results.append(dict(existing[repo],reused_existing_snapshot=True,audited_head_commit=row.get("commit")))
  elif repo in REFERENCE_ONLY:results.append({"repository":repo,"commit":row.get("commit"),"status":"reference_only","reason":"Alternative large application/monorepo; documentation and licensing recorded, no full-source download or runtime requested for this selection."})
  elif row.get("commit"):pending.append(row)
  else:results.append({"repository":repo,"status":"unavailable","error":row.get("error")})
 ROOT.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:results+=list(pool.map(download,pending))
 Path("tooling/editorial-sources.lock.json").write_text(json.dumps({"schema_version":1,"sources":results},ensure_ascii=False,indent=2))
 print("Complete snapshots:",sum(r["status"]=="downloaded" for r in results),"/",len(results),flush=True)
