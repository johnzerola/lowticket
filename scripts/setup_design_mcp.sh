#!/usr/bin/env bash
set -euo pipefail
brandos_repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$brandos_repo_dir"
mkdir -p .data/tools/design-mcp
cp tooling/design-mcp/package.json tooling/design-mcp/package-lock.json .data/tools/design-mcp/
npm ci --prefix .data/tools/design-mcp --ignore-scripts --no-audit --no-fund
cp tooling/penpot-server/pnpm-lock.yaml .data/tools/design-mcp/node_modules/@penpot/mcp/pnpm-lock.yaml
python - <<'PY'
import json
from pathlib import Path
p=Path('.data/tools/design-mcp/node_modules/@penpot/mcp/package.json');d=json.loads(p.read_text());d['packageManager']='pnpm@10.31.0';p.write_text(json.dumps(d,indent=2))
p=Path('.data/tools/design-mcp/node_modules/@penpot/mcp/packages/server/package.json');d=json.loads(p.read_text());v=d['dependencies'].get('penpot-mcp')
if v=='file:..':del d['dependencies']['penpot-mcp']
elif v is not None:raise SystemExit('Unexpected dependency; review required')
p.write_text(json.dumps(d,indent=2))
PY
export COREPACK_HOME="$brandos_repo_dir/.data/corepack"
cd .data/tools/design-mcp/node_modules/@penpot/mcp
corepack pnpm@10.31.0 install --frozen-lockfile --ignore-scripts
corepack pnpm@10.31.0 run build
