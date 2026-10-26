"""Build the existing sample through installed tools; keep earlier editions intact."""
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / ".data/artifacts/rotina21-toolchain"
TYPST = ROOT / ".data/tools/typst/typst-x86_64-unknown-linux-musl/typst"
EPUBCHECK = ROOT / ".data/tools/epubcheck/epubcheck-5.4.0/epubcheck.jar"
PYTHON = ROOT / ".data/tools/editorial-python/bin/python"


def run(args, **kwargs):
    return subprocess.run([str(arg) for arg in args], check=True, capture_output=True, text=True, timeout=90, **kwargs)


def build(emit=True):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    manuscript = ROOT / "products/rotina21/AMOSTRA.md"
    shutil.copy2(ROOT / ".data/artifacts/covers/rotina21-forest-lock-v3.png", OUTPUT / "cover.png")
    body = run(["pandoc", manuscript, "--to=typst"]).stdout
    (OUTPUT / "sample.typ").write_text((ROOT / "templates/ebook/brandos.typ").read_text().replace("{{BODY}}", body))
    run([TYPST, "compile", "--root", ROOT, "--font-path", ROOT / ".data/artifacts/rotina21-editorial/assets",
         OUTPUT / "sample.typ", OUTPUT / "rotina21-amostra.pdf"])
    for extension, fmt in [("docx", "docx"), ("epub", "epub3")]:
        run(["pandoc", manuscript, "--to", fmt, "--standalone", "--output", OUTPUT / f"rotina21-amostra.{extension}"])
    (OUTPUT / "docx-roundtrip.md").write_text(run([PYTHON, "-m", "markitdown", OUTPUT / "rotina21-amostra.docx"]).stdout)
    run([PYTHON, "-m", "weasyprint", ROOT / ".data/artifacts/rotina21-editorial/rotina21-editorial.html", OUTPUT / "rotina21-weasyprint.pdf"])
    report_path = OUTPUT / "epubcheck.json"
    check = subprocess.run(["java", "-jar", str(EPUBCHECK), str(OUTPUT / "rotina21-amostra.epub"),
                            "--json", str(report_path)], capture_output=True, text=True, timeout=90)
    report = {"stage": "sample_only", "manuscript": str(manuscript.relative_to(ROOT)),
              "new_manuscript_written": False, "cover_original_preserved": True,
              "epubcheck_returncode": check.returncode, "epubcheck_report": str(report_path.relative_to(ROOT)),
              "artifacts": [str(p.relative_to(ROOT)) for p in OUTPUT.iterdir() if p.suffix in (".pdf", ".docx", ".epub")]}
    (OUTPUT / "build.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    if check.returncode:
        raise RuntimeError(f"EPUBCheck failed; inspect {report_path}: {check.stdout} {check.stderr}")
    if emit:
        print(json.dumps(report, ensure_ascii=False))
    return report


if __name__ == "__main__":
    build()
