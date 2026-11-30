# OpenCreator（原 KrillinAI）视频翻译运行时

本技能保留 OpenCreator 中可直接运行的 KrillinAI 视频翻译、字幕和配音链路，以及 7 个配套 Agent Skills：

- `skills/krillinai-cli/`：CLI 命令、配置、JSON、进度、manifest 与错误约定
- `skills/krillinai-subtitle/`：下载或转写、翻译与字幕导出
- `skills/krillinai-tts/`：目标语言配音与可选成片重制
- `skills/krillinai-render-horizontal/`：横屏字幕或配音成片
- `skills/krillinai-render-vertical/`：竖屏标题、字幕或配音成片
- `skills/krillinai-cover/`：封面生成
- `skills/krillinai-pipeline/`：多阶段输出计划的 dry-run 校验

完整多语 README 位于 [docs/zh/README.md](docs/zh/README.md)，其余语言版本位于 `docs/<language>/README.md`。桌面版与完整 Web 工作区不在本技能包内，可从上游 OpenCreator Releases 获取。

## 最短开始

```bash
cd runtime/krillinai
# 将示例配置复制为该目录中的本地未提交配置文件
# 按注释配置 LLM、ASR、TTS 与存储凭据
go build -o build/krillinai-cli ./cmd/cli
./build/krillinai-cli --help
```

运行链路需要 Go、FFmpeg、yt-dlp。实际可用模型、语言覆盖、外部服务费用、账号与凭据由用户配置决定。执行付费生成、上传参考素材或提交生成任务前，应先获得用户明确授权。

## 上游

- 仓库：https://github.com/krillinai/OpenCreator
- 桌面版本：v3.3.4
- 许可证：Apache-2.0
