#!/usr/bin/env bash
set -euo pipefail
brandos_repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PAPERCLIP_TELEMETRY_DISABLED=1
export HEARTBEAT_SCHEDULER_ENABLED=false
export LD_LIBRARY_PATH="$brandos_repo_dir/.data/tools/paperclip/node_modules/@embedded-postgres/linux-x64/native/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec node "$brandos_repo_dir/.data/tools/paperclip/node_modules/paperclipai/dist/index.js" "$@"
