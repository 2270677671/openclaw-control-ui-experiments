# Changelog

## v0.1.0

Initial public-facing release of `openclaw-control-ui-experiments`.

### Added
- repeatable patch workflow (`detect`, `status`, `apply`, `rollback`)
- backup-aware apply flow
- release-oriented repository structure
- self-check script (`scripts/check.sh`)
- public release notes and publish guide
- runtime loader skeleton for future hot-pluggable modules

### Experimental modules
- `session-sidebar-fixes`
- `model-probe-drawer`
- `generic-file-upload`
- `auto-compact-on-overflow`

### Notes
- still experimental
- currently hybrid: patch modules + runtime skeleton
- not an official OpenClaw plugin API
