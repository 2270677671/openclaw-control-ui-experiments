# openclaw-control-ui-experiments

A repeatable experimental patch + runtime package for enhancing the OpenClaw Control UI.

> Status: experimental, but already usable.

## What this project is

This repository packages a set of OpenClaw Control UI enhancements in two layers:

### Phase 1 — Repeatable patch package
A script-driven patch system that can:
- detect current Control UI asset files
- back them up
- apply experimental patches
- roll them back
- record applied state

### Phase 2 — Runtime loader skeleton
A runtime plugin-style direction for future hot-pluggable modules:
- register modules
- enable/disable modules
- persist module state
- support mount/unmount lifecycle

## Current experimental features

- Session sidebar fixes
  - new session no longer auto-closes the experimental sidebar
  - rename no longer gets interrupted by polling refresh
  - reduced cross-session tool-stream confusion
- Model connectivity probe drawer
  - integrated into experimental session sidebar
  - collapsible drawer
  - probe session cleanup
- Generic file upload
  - beyond image-only uploads
  - file cards for non-image attachments
  - inline text attachment fallback for text-like files
- Auto-compact on context overflow
  - conservative version: compact automatically, then ask user to resend

## Repository layout

- `scripts/` — detect / status / apply / rollback
- `modules/` — Phase 1 patch modules
- `runtime/` — Phase 2 runtime loader and future hot-pluggable modules
- `docs/` — architecture, migration, patch notes
- `state/` — local runtime/apply state (ignored in git)

## Quick start

### Detect target assets

```bash
bash control-ui-experiments/scripts/detect-targets.sh
```

### Show status

```bash
bash control-ui-experiments/scripts/status.sh
```

### Apply experimental modules

```bash
bash control-ui-experiments/scripts/apply.sh
```

### Roll back

```bash
bash control-ui-experiments/scripts/rollback.sh
```

## Notes

- This project currently targets OpenClaw Control UI asset bundles under a typical local install.
- Asset filenames may change across versions; the scripts try to detect compatible targets instead of hardcoding only one filename.
- This is an experiments repository, not an official OpenClaw plugin API.

## Publishing / sharing

Recommended repo name:

`openclaw-control-ui-experiments`

## Roadmap

See [ROADMAP.md](./ROADMAP.md).

## License

MIT
