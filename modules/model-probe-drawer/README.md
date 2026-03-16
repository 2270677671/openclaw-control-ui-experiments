# model-probe-drawer

## Purpose
Add a model connectivity probe drawer to the experimental session sidebar.

## What it covers
- model connectivity test UI
- collapsible drawer behavior
- result rendering
- probe session cleanup
- provider/model route normalization for probing

## Current implementation mode
- **Patch module**
- planned future migration target for the runtime plugin layer

## Target file
- `session-sidebar-experimental.js`

## Notes
This module is the strongest candidate for becoming the first real runtime module because it is relatively self-contained and UI-oriented.
