#!/usr/bin/env bash
# Reuse pinned sources and install local tools. Never pull heavy service images here.
set -euo pipefail
brandos_stack_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$brandos_stack_root"
python -m scripts.setup_requested_stack_sources
python scripts/integrate_requested_stack.py
python scripts/prepare_stack_services.py
python scripts/pin_stack_images.py
python scripts/prepare_posthog_stack.py
for brandos_stack_package in abook n8n; do
  mkdir -p ".data/tools/$brandos_stack_package"
  cp "tooling/$brandos_stack_package/package.json" "tooling/$brandos_stack_package/package-lock.json" ".data/tools/$brandos_stack_package/"
  npm ci --prefix ".data/tools/$brandos_stack_package" --cache "$brandos_stack_root/.data/cache/npm" --ignore-scripts --no-audit --no-fund
done
npm_config_devdir="$brandos_stack_root/.data/cache/node-gyp" npm rebuild --prefix .data/tools/n8n --cache "$brandos_stack_root/.data/cache/npm" --foreground-scripts sqlite3
python - <<'PY'
import json,shutil
from pathlib import Path
r=next(x for x in json.loads(Path('tooling/requested-stack-sources.lock.json').read_text())['sources'] if x['repository']=='gntrs/swipefile')
p=Path('.data/tools/swipefile')
if not p.exists():shutil.copytree(r['source_path'],p,ignore=shutil.ignore_patterns('.git','.brandos-source.json'))
PY
npm ci --prefix .data/tools/swipefile --cache "$brandos_stack_root/.data/cache/npm" --ignore-scripts --no-audit --no-fund
npm run build --prefix .data/tools/swipefile
python scripts/abook.py --version
python -m factory.stack check
echo 'Ferramentas locais preparadas. Perfis Docker pesados não foram iniciados; veja docs/REQUESTED_STACK_SETUP.md.'
