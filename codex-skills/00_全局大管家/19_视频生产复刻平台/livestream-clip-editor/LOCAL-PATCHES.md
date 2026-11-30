# 本地集成记录

- 上游：<https://github.com/avisii1680769-cell/livestream-clip-editor>
- 集成提交：`a89bf4f6e593fae84f15d0f06480872ad06c2d6a`
- 更新日期：2026-11-29
- 许可证：MIT

## 本地适配

- 复用上游顶层 `SKILL.md`、中英文 README、CLI 脚本和示例。
- 新增的本地 Gradio WebUI（`app.py`、`start_webui.bat`）与依赖已保留。
- 剔除版本控制与编辑器配置、开发交接文档、1.5MB 演示 GIF；README 演示图改为固定上游提交地址。

## 已知问题

- README、入口与参考文档中的 5 处路径是运行后生成的 EDL/转写文件占位，不是集成缺失文件。
