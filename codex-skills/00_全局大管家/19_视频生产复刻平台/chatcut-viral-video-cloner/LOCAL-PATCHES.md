# 本地集成记录

- 上游：<https://github.com/ChatCut-Inc/viral-video-cloner>
- 集成提交：`003331a5f9c338c7b192f131583d76d9b96df063`
- 集成日期：2026-11-29
- 许可证：Apache-2.0；示例媒体与商标另有说明。
- 中文 README：复用上游 `README.zh-CN.md`，保留英文 `README.md`。

## 本地适配

- 上游只有嵌套 `skills/viral-video-cloner/SKILL.md`，按仓库规则新增根薄路由入口。
- 保留技能正文、产品文档、负责任使用说明、定价说明、示例计划与授权文件。
- 剔除 `.git/`、`.gitignore`、`.github/`、贡献指南、重复的 `.agents/`/`.claude/` 入口和 `docs/media/` 大媒体。
- README 中本地演示主图改为固定上游提交的 raw URL。

## 已知问题

- 实际生成依赖 ChatCut Desktop 本地 MCP、登录会员与积分。
- 集成阶段不安装桌面端、不登录、不执行付费生成，只验证文件结构、入口、引用闭包与 MCP 消费。
