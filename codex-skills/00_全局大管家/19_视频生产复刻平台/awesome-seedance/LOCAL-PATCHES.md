# 本地集成记录

- 上游：<https://github.com/LearnPrompt/awesome-seedance>
- 更新提交：`3543092176c837dd9617ce42f6ff519cf4154a97`
- 更新版本：v0.3.0
- 更新日期：2026-11-29
- 许可证：MIT

## 本次变化

- 结构化案例从 843 增至 1,118；跨模型复测覆盖 481 个案例、494 次运行。
- 15 个类型子技能、双语 27 套模板、三语 README、案例分类和站点索引全部同步。
- 新增 Seedance 2.0 / 2.5 分页 gallery 的源数据，但本地仍只保留三个语言的主 gallery 索引。

## 本地适配

- 保留 `agents/skills/`、`data/`、`docs/templates/`、三语 README、主 gallery/skills 索引、关键复测证据和 LICENSE。
- 剔除每日自动生成的 gallery 分页文档、Hero 之外的营销素材/二维码、Claude Plugin 包装、CI、维护脚本、提交模板和测试 fixtures。

## 已知问题

- 上游每日用 `data/` 重建 README 和 gallery；本地以 `data/` 为事实源。案例源站链接失效时仍可直接读取结构化 prompt。
