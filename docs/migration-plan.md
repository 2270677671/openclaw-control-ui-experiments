# migration-plan

## Current state

The experimental features on a local machine may already exist as live patches inside OpenClaw Control UI built assets, typically under a directory like:

- `<openclaw-install>/dist/control-ui/assets/session-sidebar-experimental.js`
- `<openclaw-install>/dist/control-ui/assets/index-*.js`
- `<openclaw-install>/dist/control-ui/assets/index-*.css`

Examples of `<openclaw-install>` may include:
- `/opt/homebrew/lib/node_modules/openclaw`
- `/usr/local/lib/node_modules/openclaw`
- another custom install path exposed via `OPENCLAW_ASSET_ROOT`

## Migration goal

Move those live changes into standardized assets under `control-ui-experiments/`:

1. documented
2. modularized
3. script-applicable
4. script-revertible
5. ready for future runtime injection

## Recommended order

### Step 1
Establish:
- manifest
- docs
- scripts
- module README files

### Step 2
For each module, define:
- patch point list
- anchor strings
- apply logic
- rollback logic

### Step 3
Build a unified apply flow:
- auto-detect target files
- auto-backup
- auto-patch
- write state files

### Step 4
Build unified rollback:
- restore from backups
- clear applied state

### Step 5
Gradually migrate from dist patching to runtime injection.

## Current priority

Finish the repeatable-install path first, then pursue true hot-pluggable runtime behavior.
