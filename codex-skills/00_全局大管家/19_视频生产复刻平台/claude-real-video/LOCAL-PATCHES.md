# 本地集成记录

- 上游：<https://github.com/HUANGCHIHHUNGLeo/claude-real-video>
- 更新版本：v0.10.7
- 更新提交：`951f5b321a13d20e70b4cf3288d2a8fd29049fc4`
- 更新日期：2026-11-29
- 许可证：MIT

## 本地适配

- 继续采用文档层集成：保留总 README、CHANGELOG、安全/归属说明、安装脚本、MCP 清单、官方 Agent skills 与产品演示图。
- 自研根入口同步为 v0.10.7，并更新字幕限流回退、时间窗性能和 MLX 转写说明。
- 不引入上游源码、测试、benchmark、marketing、插件重复包装和个人技能备份；CLI 由上游 PyPI 包安装。

## 已知问题

- 实际视频分析依赖 Python 3.10+、ffmpeg 和 `claude-real-video[whisper]`；集成阶段不下载模型、不执行长视频转写。
