#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATUS_FILE="$ROOT/state/status.json"
mkdir -p "$ROOT/state"

DEFAULT_CANDIDATES=(
  "${OPENCLAW_ASSET_ROOT:-}"
  "/opt/homebrew/lib/node_modules/openclaw/dist/control-ui/assets"
  "/usr/local/lib/node_modules/openclaw/dist/control-ui/assets"
)

ASSET_ROOT=""
for candidate in "${DEFAULT_CANDIDATES[@]}"; do
  [[ -z "$candidate" ]] && continue
  if [[ -d "$candidate" ]]; then
    ASSET_ROOT="$candidate"
    break
  fi
done

if [[ -z "$ASSET_ROOT" ]]; then
  echo "[detect-targets] no asset root found." >&2
  echo "Set OPENCLAW_ASSET_ROOT or install OpenClaw in a supported default location." >&2
  exit 1
fi

SESSION_SIDEBAR="$ASSET_ROOT/session-sidebar-experimental.js"
INDEX_JS="$(ASSET_ROOT="$ASSET_ROOT" python3 - <<'PY'
import os
from pathlib import Path
root = Path(os.environ['ASSET_ROOT'])
candidates = sorted(root.glob('index-*.js'))
preferred = []
for p in candidates:
    try:
        text = p.read_text()
    except Exception:
        continue
    score = 0
    if 'async function mh(e,t,n){' in text:
        score += 2
    if 'Ua=`*/*`' in text:
        score += 4
    if 'function oab(e){' in text:
        score += 4
    if 'async function sab(e){' in text:
        score += 4
    preferred.append((score, str(p)))
preferred.sort(key=lambda x: (x[0], x[1]))
print(preferred[-1][1] if preferred else '')
PY
)"
INDEX_CSS="$(find "$ASSET_ROOT" -maxdepth 1 -type f -name 'index-*.css' | sort | tail -n 1)"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

cat > "$STATUS_FILE" <<JSON
{
  "checkedAt": "$NOW",
  "assetRoot": "$ASSET_ROOT",
  "targets": {
    "sessionSidebar": "$SESSION_SIDEBAR",
    "indexJs": "$INDEX_JS",
    "indexCss": "$INDEX_CSS"
  }
}
JSON

echo "[detect-targets] assetRoot: $ASSET_ROOT"
echo "[detect-targets] sessionSidebar: $SESSION_SIDEBAR"
echo "[detect-targets] indexJs: $INDEX_JS"
echo "[detect-targets] indexCss: $INDEX_CSS"
echo "[detect-targets] wrote: $STATUS_FILE"
