# GitHub Publish Guide

## Suggested repository name

`openclaw-control-ui-experiments`

## Suggested visibility

- public, if you want other OpenClaw users to try and contribute
- private first, if you want one more cleanup/review round

## Before pushing

Run:

```bash
bash control-ui-experiments/scripts/check.sh
```

Optionally also run:

```bash
bash control-ui-experiments/scripts/detect-targets.sh
bash control-ui-experiments/scripts/status.sh
```

## Important

Do **not** commit local runtime state such as:
- `state/status.json`
- `state/applied.json`
- `state/backups.json`
- backup artifacts under `state/backups/`

`.gitignore` already excludes these.

## Suggested first commit message

```text
chore: initialize openclaw control ui experiments package
```

## Suggested first release tag

```text
v0.1.0
```

## Suggested repository description

```text
Repeatable experimental patch + runtime package for enhancing the OpenClaw Control UI.
```
