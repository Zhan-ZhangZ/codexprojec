---
name: hyperframes
description: "基于 HTML、CSS 与 GSAP 的开源视频编排和渲染引擎。用于生成产品发布片、动态海报、解说视频、音乐卡点、口播包装、数据动效与字幕，也支持参考视频逐帧复刻、风格采样和 Remotion 迁移，通过 CLI 渲染为 MP4。Leading Words: HTML视频引擎, GSAP时间轴, 视频复刻, 风格采样, 产品宣传片, 音乐卡点, 动态图形, MP4渲染"
metadata:
  upstream: github.com/heygen-com/hyperframes
  version: "0.9.106"
---

# hyperframes

- **项目主页**：https://github.com/heygen-com/hyperframes
- **上游版本**：v0.9.106（2026-11-29 覆盖更新）

## 功能说明

HyperFrames 是一个把 HTML、CSS、JavaScript、媒体和可 seek 动画渲染为确定性 MP4 的开源视频引擎（Apache-2.0）。Agent 用暂停的 GSAP 时间轴编写 `index.html` 与场景合成，通过 CLI 完成检查、截帧、预览、渲染、分享和云渲染。

工具本体经 npm 分发（`npx hyperframes`），约 450 个注册表块与组件在运行时安装；本仓库保留**技能层、CLI 使用知识、运行契约与产品文档**，不展开 monorepo 包源码和官网构建资产。

## 技能集（skills/，9 个正式发布技能）

**核心集**
- `hyperframes` — 任何视频、动效、字幕或 overlay 任务的首读入口：渲染契约、创作循环和视频类型路由
- `hyperframes-cli` — 按任务使用 CLI：初始化、检查、截帧、时间线、预览、渲染、分享、历史和故障恢复
- `hyperframes-registry` — 发现并安装可编辑的注册表块与组件；先查现成图表、转场、标题、地图、3D 等
- `media-use` — 获取、生成、处理与混音 BGM、音效、图片、图标、Logo、配音、数字人、转写、抠像和调色
- `reverse-any-video` — 把任意参考视频重建为可编辑 HyperFrames 工程，并逐帧对照原片验证
- `style-sampling` — 按五种成熟视频风格制作新主题：拼贴解说、财经解说、动态科学解说、3D 品牌和 3D 真案

**按需安装**
- `figma` — 把 Figma 资产、品牌 token、组件和分镜转成可驱动的视频画面
- `slideshow` — 制作带碎片揭示、分支、热点导航和讲者模式的交互式演示稿
- `remotion-to-hyperframes` — 把 Remotion 及 Motion Canvas、Lottie、Three.js、Canvas 等现有视频代码或成片迁入 HyperFrames

## 最短执行路径

1. 先读 `skills/hyperframes/SKILL.md` 锁定渲染契约与本任务类型。
2. 新项目运行 `npx hyperframes init <dir> --skip-skills --skill=hyperframes`；已有项目先用 `npx hyperframes timeline --json` 和 `history` 理解当前状态。
3. 需要现成视觉先查 `hyperframes-registry`；需要素材或声音交给 `media-use`；参考视频复刻交给 `reverse-any-video`。
4. 修改后运行 `npx hyperframes check --json`，修复全部 error，再截帧检查真实画面；成片用 `snapshot --review` 并按 `references/review.md` 审片。
5. 仅在用户批准、明确要求文件或明确要求不停顿后渲染；默认先停在 Studio 预览。

## 关键目录

- `skills/`：9 个上游正式发布技能，包含各自的 `SKILL.md`、references、scripts 和必要资源
- `docs/`：产品文档、CLI/SDK/包参考、概念、渲染契约、Studio 与部署指南
- `docs/contracts/` 与 `docs/schema/`：确定性与合成探针等运行契约
- `examples/`：AWS Lambda、GCP Cloud Run、Kubernetes Jobs 部署模板
- `plugin.json`、`assets/`、`README.md`：插件元数据、品牌资源和上游项目说明

## 前置条件

- Node.js 22+
- FFmpeg
- 本地/云渲染、HeyGen 媒体能力和注册表网络安装的具体边界，按对应技能正文与 CLI 输出确认

## 失败处理

- `check`、`lint` 或 render 失败时先读取 JSON 与 `Fix:` 行，不从旧文档猜行为。
- Studio 或 headless Chrome 被宿主沙箱拦截时说明需要授权的操作，不虚构预览或成片结果。
- HyperFrames Pro 能力、媒体额度或云渲染不可用时，回到本地能力与现有素材继续，不擅自购买或发布。
- 上游技能缺陷只登记到 `LOCAL-PATCHES.md` 并规避，不在集成包内改写作者逻辑。
