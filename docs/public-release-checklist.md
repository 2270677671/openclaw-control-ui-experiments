# Public Release Checklist

## Before publishing to GitHub

- [x] Add README
- [x] Add LICENSE
- [x] Add CONTRIBUTING
- [x] Add ROADMAP
- [x] Ignore local state files via `.gitignore`
- [x] Remove hard dependency on one absolute workspace path
- [x] Allow configurable asset root via `OPENCLAW_ASSET_ROOT`

## Recommended repository name

- `openclaw-control-ui-experiments`

## Recommended first release scope

Publish Phase 1 + Phase 2 skeleton:
- Phase 1 patch package fully working
- Phase 2 runtime loader skeleton clearly labeled experimental

## Recommended README wording

Describe this project as:
- experimental
- repeatable
- script-driven
- patch + runtime hybrid

Avoid describing it as:
- official plugin system
- stable across every OpenClaw version
- guaranteed zero-maintenance

## After publishing

Recommended next tasks:
1. add runtime shared libs
2. migrate `model-probe-drawer` into first real runtime module
3. add compatibility matrix doc
4. test on another machine / another OpenClaw install path
