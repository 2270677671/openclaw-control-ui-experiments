# Release Notes — v0.1.0

## Summary

Initial public-facing release of `openclaw-control-ui-experiments`.

This version packages a set of experimental Control UI enhancements into a repeatable patch workflow, while also starting a runtime-loader direction for future hot-pluggable modules.

## Included in v0.1.0

### Phase 1 — Repeatable patch package
- target detection for Control UI assets
- backup-aware apply workflow
- rollback workflow
- status inspection workflow
- module-based patch structure

### Experimental features
- session sidebar fixes
  - prevent new-session auto-close
  - avoid rename interruption during polling
  - reduce cross-session tool stream confusion
- model probe drawer
  - integrated into the experimental sidebar
  - collapsible drawer UI
  - probe cleanup behavior
- generic file upload
  - non-image attachment support
  - file-card display styles
  - inline text fallback for text-like files
- auto compact on context overflow
  - conservative recovery flow
  - compact first, then prompt user to resend

### Phase 2 — Runtime groundwork
- runtime loader skeleton
- module registration API
- enable/disable/list/status/boot API surface
- local state persistence concept

## Notes

- This is an experiments repository, not an official OpenClaw plugin API.
- Compatibility may vary by OpenClaw build and Control UI asset layout.
- Current scripts try to detect compatible asset bundles instead of depending on one fixed filename.

## Recommended next step after v0.1.0

- build runtime shared libraries
- migrate `model-probe-drawer` into the first real runtime module
- define runtime/patch coexistence rules
- test on additional machines and install paths
