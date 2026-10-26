"""Read pinned upstream documentation without executing third-party code."""
import concurrent.futures
import json
from pathlib import Path
from scripts.audit_factory_stack import audit
REPOS = [
 "anthropics/skills", "greensock/GSAP", "mrdoob/three.js",
 "firecrawl/firecrawl", "upstash/context7", "oraios/serena",
 "juliangarnier/anime", "ibelick/motion-primitives", "uiverse-io/galaxy",
 "realvjy/3dicons", "Panniantong/Agent-Reach", "jo-inc/camofox-browser",
 "coreyhaines31/marketingskills", "pipeboard-co/meta-ads-mcp",
 "codegobrrrr9/metads-handbrake", "thenavidm/facebook-ad-library-mcp-cli",
 "vercel-labs/agent-skills", "google-labs-code/stitch-skills",
]
if __name__ == "__main__":
 root=Path("market_research/2026-10-21/extended_stack")
 root.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  rows=list(pool.map(audit,REPOS))
 (root/"repository_audit.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 for row in rows:
  print(row["repository"],row.get("commit",row.get("error")),[(n,len(f["content"])) for n,f in row["files"].items() if "content" in f],flush=True)
