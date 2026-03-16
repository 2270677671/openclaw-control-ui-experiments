# control-ui-experiments 架构说明

## 目标

把当前 OpenClaw Control UI 上的实验性改动，从“手工修改 dist 产物”演进为：

1. 可重复安装
2. 可回滚
3. 可跨机器迁移
4. 可枚举当前启用能力
5. 可逐步过渡到真正热插拔

## 分阶段路线

### Phase 1：可重复安装包
- 允许 patch dist 产物
- 通过脚本统一管理
- 保留文档、模块划分、状态记录
- 目标是“升级后快速重现”

### Phase 2：注入式模块
- 尽量减少直接改 bundle
- 通过页面注入或 loader 统一挂载
- 每个实验功能都有 mount/unmount
- 支持局部启停

### Phase 3：正式插件系统
- 在 OpenClaw 控制台源码中增加官方插件入口
- 生命周期、版本兼容、配置能力标准化

## 模块边界

### 1. session-sidebar-fixes
负责：
- 新建会话不自动关闭
- 重命名防轮询打断
- 切换会话时 tool 信息防串台

### 2. model-probe-drawer
负责：
- 模型联通性测试
- 结果展示
- probe session 清理
- provider/model 路由纠偏

### 3. generic-file-upload
负责：
- 通用文件上传
- 文件预览卡片
- 文本类附件自动内联

### 4. auto-compact-on-overflow
负责：
- 识别上下文超限发送失败
- 自动触发 compact
- 给出保守提示，不自动重发

## 推荐状态文件

- `state/status.json`
  - 当前检测到的目标文件
  - 当前实验包版本
  - 最近一次检查时间

- `state/backups.json`
  - 应用 patch 前的备份记录
  - 文件路径、hash、备份时间

- `state/applied.json`
  - 当前机器实际启用的实验功能
  - 应用时间
  - 目标文件版本线索

## 兼容策略

当前 dist 产物文件名带 hash，例如：
- `index-UvgeZ3yV.js`
- `index-DmrclaY-.css`

因此 apply 脚本必须优先支持：
1. 自动扫描目标目录
2. 识别最新 `index-*.js`
3. 识别最新 `index-*.css`
4. 校验关键锚点是否存在
5. 再决定是否应用 patch

## 后续要求

后面真正进入 Phase 2 时，每个模块都应具备：
- `mount(ctx)`
- `unmount(ctx)`
- `describe()`
- `compatibility()`
