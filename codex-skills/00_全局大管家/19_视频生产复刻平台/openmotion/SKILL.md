---
name: openmotion
description: "OpenMotion 开源 AI 视频创作工作室。支持从参考视频复刻、模板改编、原创动效视频、后续剪辑、素材生成、预览与 MP4 导出；通过 Cloud Streamable HTTP MCP 和 OAuth 2.1 接入，并提供导演、复刻、模板、生产、媒体、游戏与 Design Studio 工作流。"
metadata:
  upstream: github.com/nexu-io/openmotion
  upstream_commit: 05a28737dc8e12da3909219b81eda812c99a112e
---

# OpenMotion

OpenMotion 是由 Agent 驱动的视频创作工作台。默认路径是连接 OpenMotion Cloud
Streamable HTTP MCP，在云端创建或续接可编辑视频工程，并通过同一工作区预览和导出
MP4。当前技能包收录产品文档、安装契约和九个上游子技能；应用运行时源码不随本技能
发布。

## 开始之前

1. 先检查当前宿主是否已经提供 `openmotion_*` 工具，并确认 `openmotion` MCP 地址是
   Streamable HTTP。工作连接应指向用户指定的部署源，默认是
   `https://app.open-design.ai/mcp`。
2. 已连接时调用 `openmotion_get_project` 验证工作区，并续接已有工程。不要重复安装、
   重新授权或清理用户工程。
3. 未连接时读取 [Cloud MCP 接入指南](docs/install.md)，按当前宿主完成 OAuth 2.1；
   仅在用户明确要求本地源码、自托管或旧版 npm 路径时使用相应文档。连接和引导本身
   不授权创建、导出或付费生成。

## 子技能路由

按本轮目标选择一个最窄入口，直接读取对应 `SKILL.md`。已经选中的专业入口继续执行，
不要返回根入口重复选路。

| 用户目标 | 入口 |
| --- | --- |
| 首次接入、连接检查、选择工作流 | [`skills/openmotion/SKILL.md`](skills/openmotion/SKILL.md) |
| 原创视频、叙事、动作、声音或创作审片 | [`skills/openmotion-director/SKILL.md`](skills/openmotion-director/SKILL.md) |
| 复刻参考视频，或按参考片的节奏和结构制作本次作品 | [`skills/openmotion-recreate/SKILL.md`](skills/openmotion-recreate/SKILL.md) |
| 浏览、比较或改编已有可编辑模板 | [`skills/openmotion-template-to-video/SKILL.md`](skills/openmotion-template-to-video/SKILL.md) |
| 把参考视频制作成可复用模板 | [`skills/openmotion-video-to-template/SKILL.md`](skills/openmotion-video-to-template/SKILL.md) |
| 在既定创作决定下修改工程、预览、排错和导出 | [`skills/openmotion-production/SKILL.md`](skills/openmotion-production/SKILL.md) |
| 单独生成、查询或检查图片、视频、语音和音乐素材 | [`skills/openmotion-media/SKILL.md`](skills/openmotion-media/SKILL.md) |
| 制作、改版、验证或发布可玩网页游戏 | [`skills/openmotion-game/SKILL.md`](skills/openmotion-game/SKILL.md) |
| Design Studio HTML 原型、演示稿、文档和评论 | [`skills/openmotion-design/SKILL.md`](skills/openmotion-design/SKILL.md) |

完整路由和 MCP 资源契约见 [docs/skills.md](docs/skills.md)。

## 资料入口

- [中文 README](README.zh-CN.md)：安装方式、能力、Agent 接入、示例和架构。
- [English README](README.md)：上游英文原文。
- [Cloud MCP 接入指南](docs/install.md)：OAuth、连接验证和首次引导。
- [Skill 路由](docs/skills.md)：九个入口、MCP resources 与工具边界。
- [LOCAL-PATCHES.md](LOCAL-PATCHES.md)：本次覆盖集成、瘦身和已知边界。

## 完成标准

按用户请求交付实际工程、编辑结果或导出文件；说明使用的工作区、工程身份、实际验证
范围以及仍未配置或未验证的能力。技术检查或 MCP 调用成功不能替代实际播放和人工视觉
验收。
