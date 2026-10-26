"""Download selected pinned source trees; do not run dependencies or hooks."""
import concurrent.futures,json,subprocess
from pathlib import Path
from scripts.download_factory_sources import download,ROOT
BASE=Path("market_research/2026-10-21/extended_stack")
SELECTED=["anthropics/skills","upstash/context7","oraios/serena","juliangarnier/anime","ibelick/motion-primitives","AThevon/genjutsu","singhharsh1708/scrollcraft","THU-MAIC/OpenMAIC","firecrawl/firecrawl-mcp-server","Panniantong/Agent-Reach","vercel-labs/agent-skills","google-labs-code/stitch-skills"]
if __name__=="__main__":
 rows={r["repository"]:r for name in ["repository_audit.json","additional_audit.json"] for r in json.loads((BASE/name).read_text())}
 selected=[]
 for repo in SELECTED:
  row=rows[repo]
  if not row.get("commit"):
   try:
    result=subprocess.run(["git","ls-remote",f"https://github.com/{repo}.git","HEAD"],capture_output=True,text=True,timeout=20,check=True)
    row["commit"]=result.stdout.split()[0]
   except Exception as e:
    print(repo,str(e),flush=True)
    continue
  selected.append(row)
 (BASE/"selected_commits.json").write_text(json.dumps(selected,ensure_ascii=False,indent=2))
 ROOT.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(download,selected))
 Path("tooling/extended-sources.lock.json").write_text(json.dumps({"schema_version":1,"sources":results},ensure_ascii=False,indent=2))
