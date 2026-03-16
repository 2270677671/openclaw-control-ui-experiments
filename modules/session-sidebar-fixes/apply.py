#!/usr/bin/env python3
from pathlib import Path
import sys


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old in text:
        return text.replace(old, new, 1)
    if new in text:
        print(f"[session-sidebar-fixes] already applied: {label}")
        return text
    raise SystemExit(f"[session-sidebar-fixes] anchor not found: {label}")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: apply.py <session-sidebar-experimental.js>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text()

    text = replace_once(
        text,
        """function ensureSidebarPolling(app) {\n  if (sidebarPollTimer != null) return;\n  sidebarPollTimer = window.setInterval(async () => {\n    if (!isEnabled()) return;\n    const host = document.getElementById(HOST_ID);\n    if (!host || !host.classList.contains('open')) return;\n    try {\n      await loadSessionsFor(app);\n      await renderHost(app);\n    } catch (err) {\n      console.warn('[session-sidebar] poll failed', err);\n    }\n  }, 2500);\n}\n""",
        """function ensureSidebarPolling(app) {\n  if (sidebarPollTimer != null) return;\n  sidebarPollTimer = window.setInterval(async () => {\n    if (!isEnabled()) return;\n    const host = document.getElementById(HOST_ID);\n    if (!host || !host.classList.contains('open')) return;\n    try {\n      await loadSessionsFor(app);\n      if (!editingSessionKey) {\n        await renderHost(app);\n      }\n    } catch (err) {\n      console.warn('[session-sidebar] poll failed', err);\n    }\n  }, 2500);\n}\n""",
        "ensureSidebarPolling",
    )

    text = replace_once(
        text,
        """async function switchSession(app, sessionKey) {\n  if (!app || !sessionKey || app.sessionKey === sessionKey) return;\n  app.sessionKey = sessionKey;\n  app.chatMessage = '';\n  app.chatAttachments = [];\n  app.chatStream = null;\n  app.chatStreamStartedAt = null;\n  app.chatRunId = null;\n  app.chatQueue = [];\n  setLastSessionKey(sessionKey);\n  if (typeof app.applySettings === 'function') {\n    app.applySettings({ ...app.settings, sessionKey, lastActiveSessionKey: sessionKey });\n  }\n  if (typeof app.loadAssistantIdentity === 'function') {\n    await app.loadAssistantIdentity();\n  }\n  await loadChatHistoryFor(app, sessionKey);\n  app.requestUpdate?.();\n}\n""",
        """async function switchSession(app, sessionKey, options = {}) {\n  if (!app || !sessionKey || app.sessionKey === sessionKey) return;\n  editingSessionKey = '';\n  editingSessionValue = '';\n  app.sessionKey = sessionKey;\n  app.chatMessage = '';\n  app.chatAttachments = [];\n  app.chatMessages = [];\n  app.chatStream = null;\n  app.chatStreamStartedAt = null;\n  app.chatRunId = null;\n  app.chatQueue = [];\n  if (typeof app.resetToolStream === 'function') app.resetToolStream();\n  if (typeof app.resetChatScroll === 'function') app.resetChatScroll();\n  setLastSessionKey(sessionKey);\n  if (typeof app.applySettings === 'function') {\n    app.applySettings({ ...app.settings, sessionKey, lastActiveSessionKey: sessionKey });\n  }\n  if (typeof app.loadAssistantIdentity === 'function') {\n    await app.loadAssistantIdentity();\n  }\n  if (!options.skipHistory) {\n    await loadChatHistoryFor(app, sessionKey);\n  }\n  app.requestUpdate?.();\n}\n""",
        "switchSession",
    )

    text = replace_once(
        text,
        """async function createNewSession(app) {\n  const key = createSessionKey();\n  if (!app.sessionsResult || !Array.isArray(app.sessionsResult.sessions)) {\n    app.sessionsResult = { sessions: [] };\n  }\n  const sessions = Array.isArray(app.sessionsResult.sessions)\n    ? app.sessionsResult.sessions.map((row) => ({ ...row, active: false }))\n    : [];\n  sessions.unshift({ key, label: '新会话', kind: 'chat', active: true, lastMessageText: '' });\n  app.sessionsResult = { ...app.sessionsResult, sessions };\n  await switchSession(app, key);\n  app.chatMessages = [];\n  app.chatThinkingLevel = null;\n  app.chatStream = null;\n  app.chatRunId = null;\n  app.chatStreamStartedAt = null;\n  app.lastError = null;\n  app.requestUpdate?.();\n  return key;\n}\n""",
        """async function createNewSession(app) {\n  const key = createSessionKey();\n  if (!app.sessionsResult || !Array.isArray(app.sessionsResult.sessions)) {\n    app.sessionsResult = { sessions: [] };\n  }\n  const sessions = Array.isArray(app.sessionsResult.sessions)\n    ? app.sessionsResult.sessions.map((row) => ({ ...row, active: false }))\n    : [];\n  sessions.unshift({ key, label: '新会话', kind: 'chat', active: true, lastMessageText: '', preview: '' });\n  app.sessionsResult = { ...app.sessionsResult, sessions };\n  await switchSession(app, key, { skipHistory: true });\n  app.chatMessages = [];\n  app.chatThinkingLevel = null;\n  app.chatStream = null;\n  app.chatRunId = null;\n  app.chatStreamStartedAt = null;\n  app.lastError = null;\n  app.requestUpdate?.();\n  return key;\n}\n""",
        "createNewSession",
    )

    path.write_text(text)
    print(f"[session-sidebar-fixes] patched: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
