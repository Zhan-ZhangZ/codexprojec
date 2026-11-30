# 本地集成记录

- 上游：<https://github.com/SamurAIGPT/Generative-Media-Skills>
- 更新提交：`66b55e2a27ee554667ec255782922bae72882cc8`
- 更新日期：2026-11-29
- 许可证：MIT

## 本次变化

- README 更新 MuAPI 徽章、相关 API/MCP 项目、OpenCode 接入说明与最新模型/工作流链接。
- 核心 `core/` 与 60 个 `library/` 子技能保持同步；本次无新增独立子技能路径。

## 本地适配

- 保留一条可调用树：`core/`、`library/`、README、LICENSE、schema 数据和运行产物。
- 剔除重复的 OpenCode/Codex Plugin 包装、CI、图标、忽略配置与上游安全说明。
- README 的 OpenCode 段落改写为直接复用本技能目录中的 `core/` 与 `library/`，避免引用未发布的重复入口。

## 已知问题

- 全部生成、编辑和轮询脚本依赖 `muapi-cli`、`MUAPI_API_KEY` 与账户额度；集成阶段只验证结构、脚本语法和引用闭包，不执行付费生成。
