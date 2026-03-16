# Contributing

Thanks for contributing to `openclaw-control-ui-experiments`.

## What to include in issues

Please include:
- OpenClaw version (if known)
- Control UI asset filenames under `dist/control-ui/assets`
- Which script you ran (`detect-targets.sh`, `apply.sh`, etc.)
- Whether the problem affects patch modules, runtime modules, or both
- Relevant console errors / screenshots

## Pull request guidelines

Prefer small, reviewable PRs:
- one module at a time
- one compatibility fix at a time
- one runtime feature at a time

## Patch module changes

If editing a patch module, update:
- `modules/<name>/README.md`
- `modules/<name>/spec.json`
- `modules/<name>/apply.py`
- any relevant docs in `docs/`

## Runtime module changes

If editing runtime modules, keep them:
- mountable
- unmountable
- isolated from other modules
- defensive against missing DOM targets
