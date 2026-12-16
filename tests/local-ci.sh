#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
ruff format --check --no-cache src tests
ruff check --no-cache src tests
pyright src tests
node --check src/seriesweave/ui/desk.js
node --check tests/browser.cjs
python3 -I -B -S tests/check.py
SEMGREP_SEND_METRICS=off semgrep scan --disable-version-check --metrics=off --config tests/security.yml --error src/seriesweave/*.py tests/*.py src/seriesweave/ui/desk.js tests/browser.cjs
gitleaks dir --no-banner --redact=100 src
gitleaks dir --no-banner --redact=100 tests
if [[ "${1:-}" = "--browser" ]]; then
  node tests/browser.cjs "${2:-}"
fi
