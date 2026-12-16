#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
ruff format --check --no-cache src tests
ruff check --no-cache src tests
pyright src tests
node --check src/seriesweave/ui/desk.js
node --check tests/browser.cjs
python3 -I -B -S tests/check.py
python3 -I -B -S tests/reproduce.py > /dev/null
echo "E6 and F3 artifact verification passed."
(cd src && python3 -E -B -S -m seriesweave.hybrid summary) | cmp - src/seriesweave/residual-report.json
echo "Residual evidence matched the dashboard byte for byte."
SEMGREP_SEND_METRICS=off semgrep scan --disable-version-check --metrics=off --config tests/security.yml --error src/seriesweave/*.py tests/*.py src/seriesweave/ui/desk.js tests/browser.cjs
gitleaks dir --no-banner --redact=100 src
gitleaks dir --no-banner --redact=100 tests
if [[ -n "${SERIESWEAVE_PILOT:-}" ]]; then
  python3 -I -B -S tests/pilot_check.py > /dev/null
  echo "Pinned Eurostat replay, coordinate controls and optimizer checks passed."
fi
if [[ "${1:-}" = "--browser" ]]; then
  node tests/browser.cjs "${2:-}"
fi
