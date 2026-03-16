const STORAGE_KEY = 'openclaw.control-ui-experiments.runtime.v1';

function loadState() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
  } catch {
    return {};
  }
}

function saveState(state) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {}
}

function findAppHost() {
  return document.querySelector('openclaw-app') || document.querySelector('[data-openclaw-app]') || null;
}

function createRegistry() {
  const modules = new Map();
  const mounted = new Map();
  let booted = false;

  function makeCtx(id) {
    return {
      id,
      appHost: findAppHost(),
      now: () => Date.now(),
      log: (...args) => console.log(`[control-ui-experiments:${id}]`, ...args),
    };
  }

  function register(mod) {
    if (!mod || !mod.id) throw new Error('module.id required');
    modules.set(mod.id, mod);
    return api;
  }

  function list() {
    return [...modules.values()].map((mod) => ({
      id: mod.id,
      title: mod.title || mod.id,
      enabledByDefault: !!mod.enabledByDefault,
      mounted: mounted.has(mod.id),
    }));
  }

  function status() {
    return {
      booted,
      registered: list(),
      state: loadState(),
    };
  }

  function enable(id) {
    const mod = modules.get(id);
    if (!mod) throw new Error(`unknown module: ${id}`);
    if (mounted.has(id)) return api;
    const ctx = makeCtx(id);
    const cleanup = typeof mod.mount === 'function' ? mod.mount(ctx) : null;
    mounted.set(id, typeof cleanup === 'function' ? cleanup : () => {});
    const state = loadState();
    state[id] = { enabled: true, updatedAt: new Date().toISOString() };
    saveState(state);
    return api;
  }

  function disable(id) {
    const cleanup = mounted.get(id);
    if (cleanup) {
      try { cleanup(); } catch (err) { console.warn('[control-ui-experiments] cleanup failed', id, err); }
      mounted.delete(id);
    }
    const state = loadState();
    state[id] = { enabled: false, updatedAt: new Date().toISOString() };
    saveState(state);
    return api;
  }

  function boot() {
    if (booted) return api;
    booted = true;
    const state = loadState();
    for (const mod of modules.values()) {
      const desired = state?.[mod.id]?.enabled;
      if (desired === true || (desired == null && mod.enabledByDefault)) {
        try {
          enable(mod.id);
        } catch (err) {
          console.warn('[control-ui-experiments] boot enable failed', mod.id, err);
        }
      }
    }
    return api;
  }

  const api = { register, list, status, enable, disable, boot };
  return api;
}

const api = globalThis.__OPENCLAW_EXPERIMENTS__ || createRegistry();
globalThis.__OPENCLAW_EXPERIMENTS__ = api;

export default api;
