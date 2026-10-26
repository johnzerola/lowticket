#!/usr/bin/env bash
set -euo pipefail
brandos_repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export XDG_CACHE_HOME="$brandos_repo_dir/.data/cache"
export XDG_CONFIG_HOME="$brandos_repo_dir/.data/tool-config"
export DO_NOT_TRACK=1
export HYPERFRAMES_NO_TELEMETRY=1
export HYPERFRAMES_SKIP_SKILLS=1
export HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium
export PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium
exec node "$brandos_repo_dir/.data/tools/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs" "$@"
