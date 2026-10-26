#!/usr/bin/env bash
set -euo pipefail
brandos_repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
brandos_tool_root="$brandos_repo_root/.data/tools/playwright-mcp"
mkdir -p "$brandos_tool_root"
cp "$brandos_repo_root/tooling/playwright-mcp/package.json" "$brandos_tool_root/package.json"
cp "$brandos_repo_root/tooling/playwright-mcp/package-lock.json" "$brandos_tool_root/package-lock.json"
npm --cache "${TMPDIR:-/tmp}/brandos-npm-cache" --prefix "$brandos_tool_root" ci --ignore-scripts --no-audit --no-fund
node "$brandos_tool_root/node_modules/@playwright/mcp/cli.js" --version
