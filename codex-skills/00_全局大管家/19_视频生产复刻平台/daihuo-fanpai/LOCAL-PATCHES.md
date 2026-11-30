# 本地集成记录

- 上游：<https://github.com/wangcanyu/daihuo-fanpai>
- 集成提交：`7754f2e1332971368b470fae13250fcbbf3750f8`
- 集成日期：2026-11-29
- 许可证：MIT
- 中文 README：复用上游中文 `README.md`，保留英文 `README.en.md`。

## 本地适配

- 保留顶层作者 `SKILL.md`，不做正文重写。
- 保留运行脚本、`references/`、`huantou/`、`punch_cards/` 与 `renshe/`。
- 剔除 `.git/`、`.gitignore`、`.gitattributes`、`showcase/`、`experiments/` 与展示封面。
- README 中三条本地展示媒体链接改为固定上游提交的 GitHub 媒体地址，避免瘦身造成断链。

## 已知问题

- 上游 `SKILL.md` 提及 `qianchuan/` 方法论目录，但该提交的上游仓库中没有此目录；本地不臆造内容。
- 完整执行依赖即梦、火山方舟、CosyVoice、Seed-VC、FFmpeg 或剪映草稿库等外部环境与凭据。集成阶段只验证文件结构、引用闭包与 Python 语法，不执行付费生成。
