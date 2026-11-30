---
name: OpenMontage
description: "AI 视频叙事与生产系统。支持参考视频拆解、12 条生产流水线、100+ 工具、92 个 Layer-3 Agent Skills、创作审批门与 Backlot 可视化，覆盖研究、提案、脚本、分镜、素材、剪辑、合成和发布，兼容 Remotion、HyperFrames、FFmpeg、Blender、Manim 及多家图像/视频/语音 provider。Leading Words: 参考视频复刻, AI视频制片, 12流水线, Backlot, ink-theater, Remotion, HyperFrames"
metadata:
  upstream: github.com/OpenMontageInc/OpenMontage
  upstream_commit: 2e003e65fa99a0f329478a2c1cdcf26bc481933a
---

# OpenMontage

> 上游已由 `calesthio/OpenMontage` 迁移至组织仓库 `OpenMontageInc/OpenMontage`。本技能保留完整视频生产运行层、12 条流水线、工具注册表和 92 个 Agent Skill 知识包。

## 首读入口

1. [AGENT_GUIDE.md](AGENT_GUIDE.md)：强制工作流、流水线选择、阶段执行与质量门
2. [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md)：三层知识架构、工具注册与项目边界
3. [skills/INDEX.md](skills/INDEX.md)：Layer-2 项目专用技能总表
4. [`.agents/skills/`](.agents/skills/)：92 个 Layer-3 技术知识包
5. [README_zh-CN.md](README_zh-CN.md)：中文安装、模型、费用与提示词指南

## 核心工作流

- **先选流水线**：不要把任意视频请求直接写成一次生成 prompt。先查 `pipeline_defs/`，再读 `skills/pipelines/<pipeline>/` 的阶段导演技能。
- **12 条生产流水线**：动画、动画解说、数字人口播、角色动画、电影感、切片工厂、纪录片蒙太奇、混合媒体、本地化配音、播客再利用、屏幕演示、口播剪辑。
- **100+ 工具**：先调用工具注册表查看真实可用能力、依赖、成本、provider 和可用状态；缺 key 的能力不能假装可用。
- **Backlot**：本地“活分镜板”实时显示阶段、脚本、分镜、资产生成、provider 决策与费用；剧本和资产审批会在此暂停等待用户。
- **ink-theater**：代码驱动的剧本与表演引擎，提供可编辑角色、道具、舞台、动作和镜头。
- **合成运行时**：Remotion、HyperFrames、FFmpeg、Blender、Manim、Canvas/SVG 路线按素材与交付目标选择。

## 最短能力检查

```bash
python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.support_envelope(), indent=2))"
python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu(), indent=2))"
```

新环境按 [README_zh-CN.md](README_zh-CN.md) 安装 Python、FFmpeg、Node.js 和项目依赖；所有 API key 都是可选项，但实际可用工具取决于用户配置。

## 执行原则

- 参考视频先从 transcript、节奏、场景、关键帧和视觉语言拆解，再提出 2–3 个真正不同的概念与成本路径。
- 研究、提案、剧本、分镜和资产阶段都有审批门；付费调用、外部上传、生成批量和最终发布必须获得用户明确同意。
- 不跳过质量门：ffprobe、抽帧、音频电平、字幕、时长、构图、平台规格和交付承诺必须按流水线要求验证。
- 先写项目文件与审计记录，再做长任务；对话关闭后应能从项目状态恢复。
- 识别并诚实报告缺失 provider、本地依赖、模型额度或素材权利，不以静帧幻灯片冒充真实视频。

## 关键目录

- `pipeline_defs/`：12 条流水线 manifest
- `skills/core|creative|meta|pipelines/`：项目专用技能与阶段导演
- `.agents/skills/`：92 个通用技术知识包
- `tools/`：工具实现、选择器、provider 与成本控制
- `lib/`：配置、事件、检查点、媒体评分和流水线加载
- `backlot/`、`ink-theater/`、`remotion-composer/`
- `styles/`、`schemas/`、`docs/`、`scripts/`

## 集成边界

完整源码、Layer-3 技能与必要运行资产已保留；测试、CI、重复平台包装、商业演示视频和两个大示例 MP4 未随技能发布，详见 [LOCAL-PATCHES.md](LOCAL-PATCHES.md)。AGPL-3.0 与第三方许可照上游保留。
