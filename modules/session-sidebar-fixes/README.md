# session-sidebar-fixes

## Purpose
Patch the experimental session sidebar behavior in OpenClaw Control UI.

## What it covers
- prevent new-session flow from auto-closing the sidebar
- prevent rename input from being interrupted by polling refresh
- reduce cross-session tool-stream confusion during session switching

## Current implementation mode
- **Patch module**
- applied to live Control UI dist assets via `apply.py`

## Target file
- `session-sidebar-experimental.js`

## Notes
This module is a good candidate for partial future runtime migration, but currently remains most reliable as a patch module.
