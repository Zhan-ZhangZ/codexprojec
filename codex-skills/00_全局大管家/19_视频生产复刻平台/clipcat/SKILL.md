---
name: clipcat
description: "TikTok Shop 爆款视频复刻与发布技能。用于发现 TikTok 热门带货视频，分析脚本、镜头、钩子和音乐，复用爆款提示词，围绕自己的商品完成爆款复刻、商品图生视频、UGC 视频与固定角色视频，并管理 TikTok 多账号发布、排期和草稿。适合跨境电商、TikTok Shop 选品与素材量产；需要 Clipcat 账号、API Key 和 CLI。"
metadata:
  upstream: https://github.com/Clipcat-ai/clipcat-skill
  commit: 7f850cae569dfe52c3d80be1fa454727b3228e7a
---

# Clipcat

Clipcat 是面向 TikTok Shop 的爆款视频发现、复刻、生成和发布技能。完整命令契约位于
[`skills/clipcat/SKILL.md`](skills/clipcat/SKILL.md)，中文命令参考位于
[`docs/SKILL_ZH.md`](docs/SKILL_ZH.md)。

## 使用顺序

1. 先读取 [`README_ZH.md`](README_ZH.md) 了解能力、账号与计费边界。
2. 配置 `clipcat` CLI 与 `CLIPCAT_API_KEY`；在任何生成或发布前，先运行对应子命令的 `-h`。
3. 爆款复刻、商品图生视频、自由生成和发布均使用两步确认：先展示完整参数、素材与预计费用，取得用户明确同意后再执行。
4. 需要详细参数、返回结构和故障处理时，读取 [`skills/clipcat/SKILL.md`](skills/clipcat/SKILL.md)。

## 关键边界

- 上游仓库当前未提供 LICENSE 文件；接入本库不等于获得额外再许可。
- 数据查询、生成与发布可能消耗账户积分；不得未经确认自动重试付费任务。
- 只使用有权处理的人物、商品、音乐和视频素材，并遵守平台 AI 内容标注要求。
