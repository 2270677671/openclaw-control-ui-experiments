#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
FAIL=0

check_file() {
  local path="$1"
  if [[ -f "$ROOT/$path" ]]; then
    echo "[ok] $path"
  else
    echo "[missing] $path" >&2
    FAIL=1
  fi
}

check_dir() {
  local path="$1"
  if [[ -d "$ROOT/$path" ]]; then
    echo "[ok] $path/"
  else
    echo "[missing] $path/" >&2
    FAIL=1
  fi
}

echo "== top-level =="
check_file "README.md"
check_file "LICENSE"
check_file "CONTRIBUTING.md"
check_file "ROADMAP.md"
check_file "manifest.json"
check_file ".gitignore"

echo
echo "== scripts =="
check_file "scripts/detect-targets.sh"
check_file "scripts/status.sh"
check_file "scripts/apply.sh"
check_file "scripts/rollback.sh"
check_file "scripts/check.sh"

echo
echo "== patch modules =="
check_dir "modules/session-sidebar-fixes"
check_file "modules/session-sidebar-fixes/README.md"
check_file "modules/session-sidebar-fixes/spec.json"
check_file "modules/session-sidebar-fixes/apply.py"

check_dir "modules/model-probe-drawer"
check_file "modules/model-probe-drawer/README.md"
check_file "modules/model-probe-drawer/spec.json"
check_file "modules/model-probe-drawer/apply.py"

check_dir "modules/generic-file-upload"
check_file "modules/generic-file-upload/README.md"
check_file "modules/generic-file-upload/spec.json"
check_file "modules/generic-file-upload/apply.py"

check_dir "modules/auto-compact-on-overflow"
check_file "modules/auto-compact-on-overflow/README.md"
check_file "modules/auto-compact-on-overflow/spec.json"
check_file "modules/auto-compact-on-overflow/apply.py"

echo
echo "== runtime =="
check_dir "runtime"
check_file "runtime/README.md"
check_file "runtime/manifest.json"
check_file "runtime/loader.js"
check_dir "runtime/modules"

check_dir "docs"
check_file "docs/architecture.md"
check_file "docs/migration-plan.md"
check_file "docs/public-release-checklist.md"

if [[ "$FAIL" -ne 0 ]]; then
  echo
  echo "check failed" >&2
  exit 1
fi

echo
echo "check passed"
