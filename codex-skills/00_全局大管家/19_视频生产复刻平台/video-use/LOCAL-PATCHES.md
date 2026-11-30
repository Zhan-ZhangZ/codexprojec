# 本地集成记录

- 上游：<https://github.com/browser-use/video-use>
- 更新提交：`43cfc566833548093455c9d4a46bd69913b7e552`
- 更新日期：2026-11-29
- 许可证：MIT

## 本次变化

- `render.py` 新增字幕文件路径解析：优先相对 EDL 目录查找，再尝试当前目录；缺失时明确失败，避免静默输出无字幕视频。
- 字幕切分从固定两词升级为停顿/标点感知的约 2 词节奏，并避免过短 cue 闪屏。
- 顶层 `SKILL.md`、README 和 Manim 子技能同步上游。

## 本地适配

- 保留 helpers、安装说明、Manim 子技能、静态资源与 pyproject。
- 剔除 `.git/`、`.gitignore` 与上游 `tests/`。
- 将根 `SKILL.md` 的 frontmatter `description` 适配为 manifest 中文发现描述，正文保持上游原文。

## 已知问题

- 实际转写需要 `ELEVENLABS_API_KEY`，渲染需要 ffmpeg/ffprobe；动画子技能按需安装 HyperFrames、Remotion 或 Manim。集成阶段完成 Python 语法与针对字幕切分函数的本地烟测，不调用付费转写。
