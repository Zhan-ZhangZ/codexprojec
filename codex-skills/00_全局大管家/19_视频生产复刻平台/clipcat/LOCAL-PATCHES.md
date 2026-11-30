# 本地集成记录

- 上游：<https://github.com/Clipcat-ai/clipcat-skill>
- 集成提交：`7f850cae569dfe52c3d80be1fa454727b3228e7a`
- 集成日期：2026-11-29
- 许可证：上游仓库未提供 LICENSE 文件。
- 中文文档：保留上游 `README_ZH.md` 与 `docs/SKILL_ZH.md`，英文原文保持。

## 本地适配

- 上游只有嵌套 `skills/clipcat/SKILL.md`，按仓库规则新增根薄路由入口。
- 保留 README、中文文档、完整命令参考与 CLI 契约。
- 剔除 `.git/`、`.gitignore` 与 `assets/` 演示截图和视频；README 中的媒体地址改为固定上游提交的 raw URL。

## 已知问题

- 实际执行需要安装 Clipcat CLI、配置 API Key，并可能消耗账户积分。
- 集成阶段不执行付费生成或 TikTok 发布，只验证清单、入口、文件寻址与引用闭包。
