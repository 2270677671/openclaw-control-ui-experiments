#!/usr/bin/env python3
from pathlib import Path
import sys


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old in text:
        return text.replace(old, new, 1)
    if new in text:
        print(f"[model-probe-drawer] already applied: {label}")
        return text
    raise SystemExit(f"[model-probe-drawer] anchor not found: {label}")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: apply.py <session-sidebar-experimental.js>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text()

    text = replace_once(
        text,
        "const HOST_ID = 'oc-session-sidebar-host';\nlet editingSessionKey = '';\n",
        "const HOST_ID = 'oc-session-sidebar-host';\nconst MODEL_PANEL_ID = 'oc-model-probe-panel';\nconst MODEL_PANEL_COLLAPSED_KEY = 'openclaw.control.experimental.modelProbe.collapsed.v1';\nlet editingSessionKey = '';\n",
        "model-panel-const",
    )

    text = replace_once(
        text,
        "let sidebarPollTimer = null;\nconst sessionUpdatedAtSeen = new Map();\n",
        "let sidebarPollTimer = null;\nlet modelProbeRenderTimer = null;\nlet modelProbeState = {\n  loading: false,\n  loadingModels: false,\n  models: [],\n  results: [],\n  startedAt: 0,\n  finishedAt: 0,\n  lastError: '',\n  cleanupPendingKeys: [],\n  cleanupDone: 0,\n  cleanupFailed: 0,\n};\nconst sessionUpdatedAtSeen = new Map();\n",
        "model-panel-state",
    )

    text = replace_once(
        text,
        "#${HOST_ID} .toast { position:absolute; left:12px; right:12px; bottom:12px; border:1px solid rgba(255,255,255,0.10); background:rgba(24,27,34,0.96); color:#fff; border-radius:10px; padding:8px 10px; font-size:12px; box-shadow:0 8px 30px rgba(0,0,0,0.25); }\n    @keyframes ocSessionPulse {\n",
        "#${HOST_ID} .toast { position:absolute; left:12px; right:12px; bottom:12px; border:1px solid rgba(255,255,255,0.10); background:rgba(24,27,34,0.96); color:#fff; border-radius:10px; padding:8px 10px; font-size:12px; box-shadow:0 8px 30px rgba(0,0,0,0.25); }\n    #${MODEL_PANEL_ID} {\n      border-top: 1px solid rgba(255,255,255,0.08); color: #fff;\n      display: flex; flex-direction: column; min-height: 0; flex: 0 0 auto;\n      background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));\n    }\n    #${MODEL_PANEL_ID} .mp-hdr { display:flex; align-items:center; justify-content:space-between; gap:8px; padding:10px 12px; }\n    #${MODEL_PANEL_ID} .mp-title { font-size:12px; font-weight:700; letter-spacing:0.01em; }\n    #${MODEL_PANEL_ID} .mp-sub { font-size:11px; color:rgba(255,255,255,0.62); margin-top:2px; }\n    #${MODEL_PANEL_ID} .mp-body { padding:0 12px 12px; display:flex; flex-direction:column; gap:10px; overflow:auto; max-height: 34vh; }\n    #${MODEL_PANEL_ID} .mp-actions { display:flex; align-items:center; gap:6px; }\n    #${MODEL_PANEL_ID} .mp-btn { border:1px solid rgba(255,255,255,0.10); background:rgba(255,255,255,0.06); color:#fff; border-radius:10px; padding:5px 9px; font-size:11px; cursor:pointer; }\n    #${MODEL_PANEL_ID} .mp-btn:disabled { opacity:0.5; cursor:not-allowed; }\n    #${MODEL_PANEL_ID} .mp-summary { font-size:11px; color:rgba(255,255,255,0.72); line-height:1.45; }\n    #${MODEL_PANEL_ID} .mp-list { display:flex; flex-direction:column; gap:6px; }\n    #${MODEL_PANEL_ID} .mp-item { border:1px solid rgba(255,255,255,0.08); background:rgba(255,255,255,0.03); border-radius:10px; padding:8px 9px; }\n    #${MODEL_PANEL_ID} .mp-item-head { display:flex; align-items:flex-start; justify-content:space-between; gap:10px; }\n    #${MODEL_PANEL_ID} .mp-name { font-size:11px; font-weight:600; word-break:break-word; line-height:1.4; }\n    #${MODEL_PANEL_ID} .mp-meta { font-size:10px; color:rgba(255,255,255,0.58); margin-top:3px; }\n    #${MODEL_PANEL_ID} .mp-status { font-size:10px; border-radius:999px; padding:2px 7px; border:1px solid rgba(255,255,255,0.1); white-space:nowrap; }\n    #${MODEL_PANEL_ID} .mp-status.ok { color:#b7ffe1; background:rgba(16,185,129,0.18); border-color:rgba(16,185,129,0.28); }\n    #${MODEL_PANEL_ID} .mp-status.fail { color:#ffd2d2; background:rgba(239,68,68,0.16); border-color:rgba(239,68,68,0.28); }\n    #${MODEL_PANEL_ID} .mp-status.pending { color:#d7e9ff; background:rgba(96,165,250,0.16); border-color:rgba(96,165,250,0.25); }\n    #${MODEL_PANEL_ID} .mp-err { font-size:10px; color:#ffcccc; margin-top:5px; line-height:1.4; word-break:break-word; }\n    @keyframes ocSessionPulse {\n",
        "model-panel-styles",
    )

    text = replace_once(
        text,
        "function ensureHost() {\n  let host = document.getElementById(HOST_ID);\n  if (!host) {\n    host = document.createElement('div');\n    host.id = HOST_ID;\n    document.body.appendChild(host);\n  }\n  host.classList.toggle('open', isEnabled());\n  return host;\n}\n\nfunction summarize(row) {\n",
        "function ensureHost() {\n  let host = document.getElementById(HOST_ID);\n  if (!host) {\n    host = document.createElement('div');\n    host.id = HOST_ID;\n    document.body.appendChild(host);\n  }\n  host.classList.toggle('open', isEnabled());\n  return host;\n}\nfunction ensureModelPanel() {\n  const host = ensureHost();\n  let panel = host.querySelector(`#${MODEL_PANEL_ID}`);\n  if (!panel) {\n    panel = document.createElement('div');\n    panel.id = MODEL_PANEL_ID;\n    host.appendChild(panel);\n  }\n  return panel;\n}\n\nfunction summarize(row) {\n",
        "ensure-model-panel",
    )

    if "function renderModelPanel(app) {" not in text or "function startModelPanelRenderLoop(app) {" not in text or "function escHtml(v) {" not in text:
        helper_block = """function showToast(message) {\n  const host = ensureHost();\n  const prev = host.querySelector('.toast');\n  if (prev) prev.remove();\n  const toast = document.createElement('div');\n  toast.className = 'toast';\n  toast.textContent = String(message || '').trim();\n  host.appendChild(toast);\n  window.setTimeout(() => {\n    if (toast.isConnected) toast.remove();\n  }, 1800);\n}\nfunction getSessionStatus(app, row) {\n"""

        helper_replacement = """function showToast(message) {\n  const host = ensureHost();\n  const prev = host.querySelector('.toast');\n  if (prev) prev.remove();\n  const toast = document.createElement('div');\n  toast.className = 'toast';\n  toast.textContent = String(message || '').trim();\n  host.appendChild(toast);\n  window.setTimeout(() => {\n    if (toast.isConnected) toast.remove();\n  }, 1800);\n}\nfunction escHtml(v) {\n  return String(v || '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll(\"\\\"\",'&quot;').replaceAll(\"'\",'&#39;');\n}\nfunction isModelPanelCollapsed() {\n  try { return localStorage.getItem(MODEL_PANEL_COLLAPSED_KEY) === '1'; } catch { return false; }\n}\nfunction setModelPanelCollapsed(next) {\n  try { localStorage.setItem(MODEL_PANEL_COLLAPSED_KEY, next ? '1' : '0'); } catch {}\n}\nfunction normalizeModelRow(row) {\n  const rawId = String(row?.id || row?.model || row?.name || '').trim();\n  const provider = String(row?.provider || row?.origin?.provider || '').trim();\n  const bareModel = rawId.includes('/') ? rawId.slice(rawId.indexOf('/') + 1) : rawId;\n  const resolvedId = provider && bareModel ? `${provider}/${bareModel}` : rawId;\n  return { id: rawId, provider, bareModel, resolvedId, raw: row };\n}\nfunction shortError(err) {\n  const text = String(err?.message || err || '').trim().replace(/^Error:\\s*/i, '');\n  if (!text) return '未知错误';\n  return text.length > 160 ? `${text.slice(0, 157)}…` : text;\n}\nfunction modelProbeKey() {\n  return `probe-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;\n}\nasync function fetchModelsForProbe(app) {\n  if (!app?.client || !app.connected) return [];\n  const res = await app.client.request('models.list', {});\n  const models = Array.isArray(res?.models) ? res.models.map(normalizeModelRow).filter((row) => row.id) : [];\n  modelProbeState.models = models;\n  return models;\n}\nasync function deleteProbeSession(app, key) {\n  if (!app?.client || !app.connected || !key) return false;\n  try {\n    await app.client.request('sessions.delete', { key, deleteTranscript: true });\n    return true;\n  } catch {\n    return false;\n  }\n}\nasync function probeSingleModel(app, modelRow) {\n  const key = modelProbeKey();\n  const start = Date.now();\n  const probeId = String(modelRow?.resolvedId || modelRow?.id || '').trim();\n  if (!modelProbeState.cleanupPendingKeys.includes(key)) {\n    modelProbeState.cleanupPendingKeys = [...modelProbeState.cleanupPendingKeys, key];\n  }\n  try {\n    await app.client.request('sessions.patch', { key, model: probeId });\n    await app.client.request('chat.send', {\n      sessionKey: key,\n      message: 'Reply with exactly: OK',\n      deliver: false,\n      idempotencyKey: `${key}-ping`,\n    });\n    return { model: probeId, ok: true, durationMs: Date.now() - start, error: '', originalModel: String(modelRow?.id || probeId), probeKey: key };\n  } catch (err) {\n    return { model: probeId, ok: false, durationMs: Date.now() - start, error: shortError(err), originalModel: String(modelRow?.id || probeId), probeKey: key };\n  } finally {\n    const deleted = await deleteProbeSession(app, key);\n    if (deleted) {\n      modelProbeState.cleanupDone += 1;\n      modelProbeState.cleanupPendingKeys = modelProbeState.cleanupPendingKeys.filter((item) => item !== key);\n    }\n  }\n}\nasync function runModelProbe(app) {\n  if (!app?.client || !app.connected || modelProbeState.loading) return;\n  modelProbeState.loading = true;\n  modelProbeState.loadingModels = true;\n  modelProbeState.lastError = '';\n  modelProbeState.results = [];\n  modelProbeState.cleanupPendingKeys = [];\n  modelProbeState.cleanupDone = 0;\n  modelProbeState.cleanupFailed = 0;\n  modelProbeState.startedAt = Date.now();\n  modelProbeState.finishedAt = 0;\n  try {\n    const models = await fetchModelsForProbe(app);\n    modelProbeState.loadingModels = false;\n    renderModelPanel(app);\n    for (const row of models) {\n      modelProbeState.results = [...modelProbeState.results, { model: row.resolvedId || row.id, originalModel: row.id, provider: row.provider, ok: null, durationMs: 0, error: '' }];\n      renderModelPanel(app);\n      const result = await probeSingleModel(app, row);\n      modelProbeState.results = modelProbeState.results.map((item) => item.originalModel === row.id ? { ...item, provider: row.provider, ...result } : item);\n      renderModelPanel(app);\n    }\n  } catch (err) {\n    modelProbeState.lastError = shortError(err);\n  } finally {\n    const pendingKeys = [...modelProbeState.cleanupPendingKeys];\n    for (const key of pendingKeys) {\n      const deleted = await deleteProbeSession(app, key);\n      if (deleted) {\n        modelProbeState.cleanupDone += 1;\n        modelProbeState.cleanupPendingKeys = modelProbeState.cleanupPendingKeys.filter((item) => item !== key);\n      } else {\n        modelProbeState.cleanupFailed += 1;\n      }\n    }\n    try {\n      await loadSessionsFor(app);\n    } catch {}\n    modelProbeState.loading = false;\n    modelProbeState.loadingModels = false;\n    modelProbeState.finishedAt = Date.now();\n    renderModelPanel(app);\n  }\n}\nfunction renderModelPanel(app) {\n  const panel = ensureModelPanel();\n  const collapsed = isModelPanelCollapsed();\n  const results = Array.isArray(modelProbeState.results) ? modelProbeState.results : [];\n  const okCount = results.filter((item) => item.ok === true).length;\n  const failCount = results.filter((item) => item.ok === false).length;\n  const total = Array.isArray(modelProbeState.models) && modelProbeState.models.length > 0 ? modelProbeState.models.length : results.length;\n  const rows = results.length > 0\n    ? results.map((item) => {\n        const statusClass = item.ok === true ? 'ok' : item.ok === false ? 'fail' : 'pending';\n        const statusText = item.ok === true ? '可连通' : item.ok === false ? '失败' : '测试中';\n        const title = item.originalModel && item.originalModel !== item.model\n          ? `${item.originalModel} → ${item.model}`\n          : item.model;\n        return `<div class=\"mp-item\"><div class=\"mp-item-head\"><div><div class=\"mp-name\">${escHtml(title)}</div><div class=\"mp-meta\">${escHtml(item.provider || 'unknown provider')}${item.durationMs ? ` · ${item.durationMs}ms` : ''}</div></div><span class=\"mp-status ${statusClass}\">${statusText}</span></div>${item.error ? `<div class=\"mp-err\">${escHtml(item.error)}</div>` : ''}</div>`;\n      }).join('')\n    : '<div class=\"mp-summary\">还没开始测试。</div>';\n  panel.innerHTML = collapsed\n    ? `<div class=\"mp-hdr\"><div><div class=\"mp-title\">模型联通性测试</div><div class=\"mp-sub\">${total ? `共 ${total} 个模型` : '点击展开'}${results.length ? ` · 成功 ${okCount} · 失败 ${failCount}` : ''}</div></div><div class=\"mp-actions\"><button type=\"button\" class=\"mp-btn\" id=\"oc-model-probe-toggle\">展开</button></div></div>`\n    : `<div class=\"mp-hdr\"><div><div class=\"mp-title\">模型联通性测试</div><div class=\"mp-sub\">侧边栏底部工具抽屉</div></div><div class=\"mp-actions\"><button type=\"button\" class=\"mp-btn\" id=\"oc-model-probe-run\" ${modelProbeState.loading ? 'disabled' : ''}>${modelProbeState.loading ? '测试中…' : '测试全部'}</button><button type=\"button\" class=\"mp-btn\" id=\"oc-model-probe-toggle\">折叠</button></div></div><div class=\"mp-body\"><div class=\"mp-summary\">${total ? `共 ${total} 个模型` : '等待加载模型'}${results.length ? ` · 成功 ${okCount} · 失败 ${failCount}` : ''}${modelProbeState.lastError ? ` · ${escHtml(modelProbeState.lastError)}` : ''}${modelProbeState.cleanupDone || modelProbeState.cleanupFailed || modelProbeState.cleanupPendingKeys.length ? ` · 清理成功 ${modelProbeState.cleanupDone}${modelProbeState.cleanupFailed ? ` · 清理失败 ${modelProbeState.cleanupFailed}` : ''}${modelProbeState.cleanupPendingKeys.length ? ` · 待清理 ${modelProbeState.cleanupPendingKeys.length}` : ''}` : ''}</div><div class=\"mp-list\">${rows}</div></div>`;\n  const runBtn = panel.querySelector('#oc-model-probe-run');\n  if (runBtn) runBtn.onclick = () => { void runModelProbe(app); };\n  const toggleBtn = panel.querySelector('#oc-model-probe-toggle');\n  if (toggleBtn) toggleBtn.onclick = () => { setModelPanelCollapsed(!collapsed); renderModelPanel(app); };\n}\nfunction startModelPanelRenderLoop(app) {\n  if (modelProbeRenderTimer != null) return;\n  modelProbeRenderTimer = window.setInterval(() => {\n    if (!app?.connected) return;\n    renderModelPanel(app);\n  }, 3000);\n}\nfunction getSessionStatus(app, row) {\n"""

        text = replace_once(text, helper_block, helper_replacement, "model-panel-functions")
    else:
        print("[model-probe-drawer] already applied: model-panel-functions")

    text = replace_once(
        text,
        "host.innerHTML = '<div class=\"hdr\"><span>会话</span><span><button type=\"button\" id=\"oc-session-create-btn\" style=\"border:1px solid rgba(255,255,255,0.1);background:rgba(255,255,255,0.06);color:#fff;border-radius:10px;padding:4px 8px;font-size:12px;cursor:pointer;\">+ 新建会话</button></span></div><div class=\"list\"></div>';\n",
        "host.innerHTML = '<div class=\"hdr\"><span>会话</span><span><button type=\"button\" id=\"oc-session-create-btn\" style=\"border:1px solid rgba(255,255,255,0.1);background:rgba(255,255,255,0.06);color:#fff;border-radius:10px;padding:4px 8px;font-size:12px;cursor:pointer;\">+ 新建会话</button></span></div><div class=\"list\"></div><div id=\"oc-model-probe-panel\"></div>';\n",
        "render-host-footer",
    )

    text = replace_once(
        text,
        "    list.appendChild(item);\n  }\n}\n",
        "    list.appendChild(item);\n  }\n  renderModelPanel(app);\n}\n",
        "render-host-call",
    )

    text = replace_once(
        text,
        "  if (app) await renderHost(app);\n}\n",
        "  if (app) {\n    startModelPanelRenderLoop(app);\n    await renderHost(app);\n  }\n}\n",
        "boot-render-loop",
    )

    path.write_text(text)
    print(f"[model-probe-drawer] patched: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
