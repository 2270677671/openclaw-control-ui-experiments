# Roadmap

## Phase 1 — Repeatable patch package
- [x] detect/status/apply/rollback scripts
- [x] session-sidebar-fixes auto patch
- [x] model-probe-drawer auto patch
- [x] auto-compact-on-overflow auto patch
- [x] generic-file-upload auto patch

## Phase 2 — Runtime loader
- [x] runtime loader skeleton
- [ ] runtime registry extraction
- [ ] runtime shared libs (`app`, `dom`, `storage`, `events`, `compat`)
- [ ] first real runtime module: `model-probe-drawer`
- [ ] runtime/patch coexistence rules

## Phase 3 — Plugin-grade architecture
- [ ] unified experiment manager
- [ ] runtime module UI toggle surface
- [ ] version compatibility matrix
- [ ] less reliance on direct dist patching
- [ ] optional upstreamable plugin hooks
