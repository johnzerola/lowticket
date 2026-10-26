#!/usr/bin/env bash
set -euo pipefail
brandos_repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$brandos_repo_dir"
mkdir -p .data/tools/hyperframes
cp tooling/hyperframes/package.json tooling/hyperframes/package-lock.json .data/tools/hyperframes/
npm ci --prefix .data/tools/hyperframes --ignore-scripts --no-audit --no-fund
bash scripts/hyperframes.sh --version
