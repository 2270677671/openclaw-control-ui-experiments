# runtime-loader-plan

## Phase 2 目标

将 `control-ui-experiments` 从：
- Phase 1：可重复 patch dist 产物

演进到：
- Phase 2：运行时 loader + mount/unmount 模块

## 当前已完成

- `runtime/loader.js`
- `runtime/manifest.json`
- `runtime/modules/example-module.js`
- `window.__OPENCLAW_EXPERIMENTS__` API 骨架

## 当前公开 API

- `register(module)`
- `enable(id)`
- `disable(id)`
- `list()`
- `status()`
- `boot()`

## 模块协议（当前草案）

每个运行时模块形如：

```js
{
  id: 'module-id',
  title: 'Human Title',
  enabledByDefault: false,
  mount(ctx) {
    // do work
    return () => {
      // cleanup
    }
  }
}
```

## ctx 草案

```js
{
  id,
  appHost,
  now(),
  log(...args)
}
```

## 下一步建议

1. 做一个真正有用的 runtime module
   - 优先推荐：`auto-compact-on-overflow` runtime 化
2. 再把 `model-probe-drawer` 拆成 runtime module
3. 最后尽量减少对 dist patch 的依赖

## 长期目标

最终希望实验功能具备：
- 页面内动态开关
- 升级后更少重 patch
- 模块独立生命周期
- 与 manifest / apply 脚本共存
