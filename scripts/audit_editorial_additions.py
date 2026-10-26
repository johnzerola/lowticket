"""Audit requested upstream docs, pinned to commits; do not execute remote scripts."""
import json,concurrent.futures
from pathlib import Path
from scripts.audit_factory_stack import audit
BASE=Path("market_research/2026-10-21/editorial_additions")
if __name__=="__main__":
 repos=json.loads((BASE/"requested_repositories.json").read_text())
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:rows=list(pool.map(audit,repos))
 (BASE/"repository_audit.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 for r in rows:print(r["repository"],r.get("commit",r.get("error")),flush=True)
