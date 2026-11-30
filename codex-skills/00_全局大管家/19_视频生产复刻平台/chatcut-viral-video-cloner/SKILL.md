---
name: chatcut-viral-video-cloner
description: "ChatCut 爆款视频复刻技能。用于把 TikTok、Reels、Shorts、UGC 广告或电视广告作为参考，在 ChatCut Desktop 中保留原片动作、运镜和剪辑时点，换成用户本人、商品、服装或场景。支持动作迁移、局部对象替换和批量变体；需要安装 ChatCut Desktop、登录会员并在付费生成前确认时长与积分。"
metadata:
  upstream: https://github.com/ChatCut-Inc/viral-video-cloner
  commit: 003331a5f9c338c7b192f131583d76d9b96df063
---

# ChatCut Viral Video Cloner

ChatCut 的完整复刻执行规则位于
[`skills/viral-video-cloner/SKILL.md`](skills/viral-video-cloner/SKILL.md)。

## 使用顺序

1. 先读取 [`README.zh-CN.md`](README.zh-CN.md) 和
   [`docs/how-it-works.md`](docs/how-it-works.md)。
2. 检查宿主是否已有本地 `chatcut_desktop` MCP 工具；缺失时按子技能说明安装 ChatCut Desktop。
3. 收集参考视频，以及要替换的人、商品、服装或场景素材。
4. 生成前展示目标时长、替换范围和预计积分，取得用户明确同意后调用 ChatCut。
5. 按 [`docs/responsible-use.md`](docs/responsible-use.md) 核对人物、肖像、音频和 AI 标注边界。

## 关键边界

- 只处理获得授权的真人和素材，不复刻公众人物或伪造代言。
- 参考片音频默认被保留；发布前需自行确认音频、编舞、镜头和品牌元素的使用权。
- 快速切镜、相似形状替换和大段文字仍可能失真，实际效果需在生成后人工验收。
