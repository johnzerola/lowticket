#!/usr/bin/env bash
set -euo pipefail
brandos_repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$brandos_repo_dir"
mkdir -p .data/tools/paperclip
cp tooling/paperclip/package.json tooling/paperclip/package-lock.json .data/tools/paperclip/
npm ci --prefix .data/tools/paperclip --ignore-scripts --no-audit --no-fund
python - <<'PY'
from pathlib import Path
lib=Path('.data/tools/paperclip/node_modules/@embedded-postgres/linux-x64/native/lib')
for name in ['libicuuc','libicui18n','libicudata']:
 source=lib/(name+'.so.60.2');link=lib/(name+'.so.60')
 if source.exists() and not link.exists():link.symlink_to(source.name)
PY
bash scripts/paperclip.sh --version
