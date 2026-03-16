#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANIFEST="$ROOT/manifest.json"
STATUS_FILE="$ROOT/state/status.json"
APPLIED_FILE="$ROOT/state/applied.json"
BACKUPS_FILE="$ROOT/state/backups.json"

if [[ -f "$MANIFEST" ]]; then
  echo "== manifest =="
  cat "$MANIFEST"
  echo
fi

if [[ -f "$STATUS_FILE" ]]; then
  echo "== detected targets =="
  cat "$STATUS_FILE"
  echo
else
  echo "== detected targets =="
  echo "missing: $STATUS_FILE"
  echo "tip: run bash control-ui-experiments/scripts/detect-targets.sh"
  echo
fi

if [[ -f "$APPLIED_FILE" ]]; then
  echo "== applied =="
  cat "$APPLIED_FILE"
  echo
else
  echo "== applied =="
  echo "no applied state yet"
  echo
fi

if [[ -f "$BACKUPS_FILE" ]]; then
  echo "== backups =="
  cat "$BACKUPS_FILE"
  echo
else
  echo "== backups =="
  echo "no backups recorded yet"
  echo
fi
