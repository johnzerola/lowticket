"""Install selected text profiles locally, with license; no external scripts/hooks."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROFILES={
 "brand-guardian":"design/design-brand-guardian.md",
 "ui-designer":"design/design-ui-designer.md",
 "ux-architect":"design/design-ux-architect.md",
 "ux-researcher":"design/design-ux-researcher.md",
 "visual-storyteller":"design/design-visual-storyteller.md",
 "image-prompt-engineer":"design/design-image-prompt-engineer.md",
 "frontend-developer":"engineering/engineering-frontend-developer.md",
 "pdf-engine-architect":"engineering/engineering-pdf-engine-architect.md",
 "book-co-author":"marketing/marketing-book-co-author.md",
 "content-creator":"marketing/marketing-content-creator.md",
 "instagram-curator":"marketing/marketing-instagram-curator.md",
 "social-media-strategist":"marketing/marketing-social-media-strategist.md",
 "seo-specialist":"marketing/marketing-seo-specialist.md",
 "video-optimization-specialist":"marketing/marketing-video-optimization-specialist.md",
 "paid-social-strategist":"paid-media/paid-media-paid-social-strategist.md",
 "paid-creative-strategist":"paid-media/paid-media-creative-strategist.md",
 "paid-media-auditor":"paid-media/paid-media-auditor.md",
 "tracking-specialist":"paid-media/paid-media-tracking-specialist.md",
 "experiment-tracker":"project-management/project-management-experiment-tracker.md",
 "reality-checker":"testing/testing-reality-checker.md",
 "evidence-collector":"testing/testing-evidence-collector.md",
 "accessibility-auditor":"testing/testing-accessibility-auditor.md",
 "business-strategist":"specialized/business-strategist.md",
 "agents-orchestrator":"specialized/agents-orchestrator.md",
}
def main():
 lock=json.loads((ROOT/"tooling/agency-agents-sources.lock.json").read_text())
 record=lock["sources"][0]
 if record["status"]!="downloaded":raise RuntimeError("Source download required")
 source=ROOT/record["source_path"]
 if "MIT License" not in (source/"LICENSE").read_text():raise RuntimeError("License changed; review required")
 dest=ROOT/".agents/agency-agents";dest.mkdir(parents=True,exist_ok=True)
 shutil.copy2(source/"LICENSE",dest/"LICENSE")
 profiles=[]
 for name,relative in PROFILES.items():
  content=(source/relative).read_bytes()
  path=dest/(name+".md");path.write_bytes(content)
  profiles.append({"id":name,"upstream_path":relative,"local_path":str(path.relative_to(ROOT)),"sha256":hashlib.sha256(content).hexdigest()})
 manifest={"repository":record["repository"],"commit":record["commit"],"license":"MIT","runtime_mode":"selective_reference_no_autonomous_execution","profiles":profiles}
 (ROOT/"config/orchestration/agency-roster.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
 print(json.dumps({"profiles":len(profiles),"repository":record["repository"],"commit":record["commit"]}))
if __name__=="__main__":main()
