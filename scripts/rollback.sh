#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BACKUPS_FILE="$ROOT/state/backups.json"
APPLIED_FILE="$ROOT/state/applied.json"

if [[ ! -f "$BACKUPS_FILE" ]]; then
  echo "[rollback] no backups file found: $BACKUPS_FILE" >&2
  exit 1
fi

python3 - <<PY
import json, shutil
from pathlib import Path
backups = json.loads(Path(r'''$BACKUPS_FILE''').read_text())
for entry in backups.get('entries', []):
    src = Path(entry['src'])
    bak = Path(entry['backup'])
    if bak.exists():
        shutil.copy2(bak, src)
        print(f"[rollback] restored {src} <- {bak}")
    else:
        print(f"[rollback] missing backup: {bak}")
PY

rm -f "$APPLIED_FILE"
echo "[rollback] removed applied state: $APPLIED_FILE"
echo "[rollback] done"
