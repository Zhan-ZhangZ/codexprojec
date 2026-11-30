---
name: KrillinAI
description: "OpenCreator（原 KrillinAI）的视频翻译、字幕与配音运行时。支持视频下载、云/本地 Whisper ASR、LLM 多语翻译、双语/单语字幕、声音克隆 TTS、横竖屏重制与封面生成；7 个 KrillinAI Agent Skills 可独立或串联编排，运行核心以 Go CLI/API 交付。Leading Words: OpenCreator, KrillinAI, AI视频翻译, 视频配音, 语音克隆, 双语字幕, 横竖屏重制"
metadata:
  upstream: github.com/krillinai/OpenCreator
  version: "v3.3.4"
---

# OpenCreator（原 KrillinAI）视频翻译运行时

> 上游组织/项目已由 `krillinai/KrillinAI` 迁移并更名为 `krillinai/OpenCreator`。本技能名保留 `KrillinAI` 以维持调用和文件路径稳定，能力聚焦其中仍可独立运行的视频翻译、字幕与配音链路。

## 核心入口

- **CLI / 配置 / API 契约**：[skills/krillinai-cli/SKILL.md](skills/krillinai-cli/SKILL.md)
- **Go 运行核心**：[runtime/krillinai/](runtime/krillinai/)
- **配置模板**：[runtime/krillinai/config/config-example.toml](runtime/krillinai/config/config-example.toml)
- **多语 README**：[docs/zh/README.md](docs/zh/README.md)、[README.zh-CN.md](README.zh-CN.md)，其余语言见 `docs/<language>/README.md`

## 适用任务

- 从 YouTube、Bilibili 等平台下载视频或字幕
- 云 Whisper、faster-whisper、WhisperX、WhisperKit、Whisper.cpp 等 ASR
- LLM 多语翻译、双语字幕、单语字幕、术语与时间轴修复
- 保留音色或使用托管 TTS 的跨语种配音
- 横屏/竖屏字幕版、配音版、封面生成
- 以 manifest 和 JSON 输出串联多阶段流水线

## 执行路由

1. 先完整读取 `skills/krillinai-cli/SKILL.md`，确认当前 CLI 参数、JSON 输出和错误分类。
2. 根据任务读取对应阶段 Skill：字幕、TTS、横屏、竖屏、封面或 pipeline。
3. 在 `runtime/krillinai` 中确认当前可执行安装：
   ```sh
   cd runtime/krillinai
   go build -o build/krillinai-cli ./cmd/cli
   ./build/krillinai-cli --help
   ```
4. 首次运行前以 `runtime/krillinai/config/config-example.toml` 为模板，在该目录创建本地未提交配置，凭据只保存在用户环境或本地配置中。
5. stdout 的单行 JSON 是自动化接口；不要把普通日志当结构化结果。阶段间通过工作目录里的 KrillinAI manifest 复用产物。

## 边界与安全

- 运行链路需要 Go、FFmpeg、yt-dlp；模型或 Whisper 依赖按所选 provider 延迟安装，环境检查阶段不强制预装全部能力。
- 下载平台视频、上传素材、提交付费模型任务和克隆声音前，确认用户有使用权、账号授权与预算。
- 上游完整 OpenCreator Web/Desktop 工作区、模板市场和营销视频未随本技能发布；本包只保留视频翻译运行核心、阶段 Skills、必要语言目录与字幕字体。
- 上游代码缺陷不在此包内顺手修改；登记在 `LOCAL-PATCHES.md` 并提供规避方式。
