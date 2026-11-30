# 本地集成记录

- 上游：<https://github.com/A-cat-with-carrots/OnlyShot>
- 更新版本：v0.7.0
- 更新提交：`86cbc3285070d97137ecb1ac8980ebae993299ad`
- 更新日期：2026-11-29
- 许可证：MIT

## 本地适配

- 复用上游顶层 `SKILL.md`，仅将 frontmatter `name` 适配为全库唯一名称 `OnlyShot`。
- 保留新版剧本、Ref、分镜图、4 模出片、自动初剪、合规检查、乐谱生成脚本、模板与参考资料。
- 新增保留上游 `CHANGELOG.md` 和英文 README。
- 剔除 `.git/`、`.gitignore`、`.github/`、贡献指南和 `evals/`。

## 已知问题

- 完整出片依赖即梦/Seedance CLI、模型权限和账号积分；集成阶段只验证文件结构、Python 语法与引用闭包，不执行付费生成。
