# auto-compact-on-overflow

## Purpose
Automatically trigger session compaction when chat sending fails because the conversation exceeds context limits.

## What it covers
- detect context-overflow-like send failures
- trigger `sessions.compact`
- conservative recovery message to the user

## Current implementation mode
- **Patch module**
- currently remains in patch mode because it is tightly coupled to the send error path

## Target file
- `index-*.js`

## Notes
Current behavior is intentionally conservative: compact automatically, then ask the user to resend instead of silently auto-retrying.
