#!/usr/bin/env bash
# Standalone QA-only dependency (not installed into the app or shipped in dist).
# Requires npm registry connectivity; if unavailable, exit with failure, no bypass.
set -euo pipefail
work=$(mktemp -d)
npm install --ignore-scripts --prefix "$work" --cache "$work/cache" --no-audit --no-fund @sparticuz/chromium@152.0.0 >&2
node --input-type=module -e 'const {default:Chromium}=await import(process.argv[1]);const f=await Chromium.executablePath();console.log(f);' "$work/node_modules/@sparticuz/chromium/build/index.js"
