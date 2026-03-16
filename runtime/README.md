# runtime

Phase 2 目标：把当前 experiments 从“dist patch 可重复应用”升级为“运行时可挂载/可卸载的插件雏形”。

当前这层先提供：
- loader 骨架
- 插件注册表
- enable/disable/list API
- 本地状态持久化
- mount/unmount 生命周期

后续再把现有 4 个实验模块逐步从 dist patch 迁移到 runtime module。
