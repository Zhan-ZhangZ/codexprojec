# 本地集成记录

- 上游：<https://github.com/remotion-dev/skills>
- 更新版本：4.0.547
- 更新提交：`a3f4098a2afd0e13f6a6f8c8760e275f75457ea9`
- 更新日期：2026-11-29
- 许可证：上游包内各 Skill 自带许可信息，Remotion 项目另有商业许可要求。

## 本次变化

- 官方 Skill 扩为 14 个（1 个总纲 + 13 个专项）：新增 `remotion-elements` 与 `remotion-license`。
- 同步 Markup 的分轨、阿拉伯文、色彩校正、运动模糊、视频抠像、连接式 composition 与 timing props 文档。
- 同步 Maps 的 Cesium/MapLibre/MapTiler/静态地图资料，Render 的 OpenTimelineIO，以及 Studio 交互能力。
- SVG 图标替代旧 PNG 图标，并更新 README、package metadata 与所有 Skill 描述。

## 本地适配

- 保留自研根路由并更新到 4.0.547。
- 保留完整的 `skills/`、README、package.json 与 tsconfig。
- 剔除 `.git/`、`.gitignore` 和仓库维护脚本 `scripts/`。
