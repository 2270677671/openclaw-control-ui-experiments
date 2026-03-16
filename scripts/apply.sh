#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATE_DIR="$ROOT/state"
BACKUP_DIR="$STATE_DIR/backups"
STATUS_FILE="$STATE_DIR/status.json"
APPLIED_FILE="$STATE_DIR/applied.json"
BACKUPS_FILE="$STATE_DIR/backups.json"
DETECT_SCRIPT="$ROOT/scripts/detect-targets.sh"

mkdir -p "$STATE_DIR" "$BACKUP_DIR"

bash "$DETECT_SCRIPT" >/dev/null

if [[ ! -f "$STATUS_FILE" ]]; then
  echo "[apply] missing status file after detection" >&2
  exit 1
fi

extract_json_value() {
  local key="$1"
  python3 - <<PY
import json
from pathlib import Path
p = Path(r'''$STATUS_FILE''')
obj = json.loads(p.read_text())
parts = "$1".split('.')
cur = obj
for part in parts:
    cur = cur[part]
print(cur)
PY
}

SESSION_SIDEBAR="$(extract_json_value targets.sessionSidebar)"
INDEX_JS="$(extract_json_value targets.indexJs)"
INDEX_CSS="$(extract_json_value targets.indexCss)"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"

backup_one() {
  local src="$1"
  local base
  base="$(basename "$src")"
  local dst="$BACKUP_DIR/${STAMP}-${base}.bak"
  cp "$src" "$dst"
  echo "$src|$dst"
}

B1="$(backup_one "$SESSION_SIDEBAR")"
B2="$(backup_one "$INDEX_JS")"
B3="$(backup_one "$INDEX_CSS")"

cat > "$BACKUPS_FILE" <<JSON
{
  "updatedAt": "$STAMP",
  "entries": [
    {"src": "${B1%%|*}", "backup": "${B1##*|}"},
    {"src": "${B2%%|*}", "backup": "${B2##*|}"},
    {"src": "${B3%%|*}", "backup": "${B3##*|}"}
  ]
}
JSON

python3 "$ROOT/modules/session-sidebar-fixes/apply.py" "$SESSION_SIDEBAR"
python3 "$ROOT/modules/model-probe-drawer/apply.py" "$SESSION_SIDEBAR"
python3 "$ROOT/modules/auto-compact-on-overflow/apply.py" "$INDEX_JS"
python3 "$ROOT/modules/generic-file-upload/apply.py" "$INDEX_JS" "$INDEX_CSS"

cat > "$APPLIED_FILE" <<JSON
{
  "appliedAt": "$STAMP",
  "mode": "phase-1-full-auto-patch",
  "note": "All current experimental modules are now auto-applied by script.",
  "targets": {
    "sessionSidebar": "$SESSION_SIDEBAR",
    "indexJs": "$INDEX_JS",
    "indexCss": "$INDEX_CSS"
  },
  "features": [
    {"id": "session-sidebar-fixes", "mode": "auto-patched"},
    {"id": "model-probe-drawer", "mode": "auto-patched"},
    {"id": "auto-compact-on-overflow", "mode": "auto-patched"},
    {"id": "generic-file-upload", "mode": "auto-patched"}
  ]
}
JSON

echo "[apply] backups recorded: $BACKUPS_FILE"
echo "[apply] applied state recorded: $APPLIED_FILE"
echo "[apply] note: all current modules are now auto-patched."
