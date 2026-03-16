# generic-file-upload

## Purpose
Expand Control UI chat attachments beyond image-only upload behavior.

## What it covers
- generic file selection / paste / drag-drop handling
- file-card preview for non-image attachments
- inline text fallback for text-like files
- attachment payload expansion beyond image-only mode

## Current implementation mode
- **Patch module**
- currently better suited to patching because it touches deeper chat-send behavior

## Target files
- `index-*.js`
- `index-*.css`

## Notes
This module is intentionally kept in the patch layer for now because it is more tightly coupled to the built chat pipeline.
