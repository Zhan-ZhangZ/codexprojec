# OpenCreator (formerly KrillinAI) Video Translation Runtime

This integration keeps the runnable video translation, caption and dubbing core from OpenCreator, plus seven Agent Skills that operate its KrillinAI CLI.

## Included

- `runtime/krillinai/`: Go CLI/API runtime, configuration, subtitle styles, language catalog and rendering resources.
- `skills/krillinai-*`: CLI contract, subtitle, TTS, landscape render, portrait render, cover and pipeline planning skills.
- `assets/creator-languages/`: source-language and transcription capability catalog.
- `assets/creator-subtitle-fonts/`: fallback fonts and licenses for multilingual and right-to-left subtitles.
- `docs/zh/`: Chinese OpenCreator product documentation.

The full OpenCreator Web/Desktop workspace, creation-template marketplace, application packages and preview-video library are intentionally not duplicated here. Download the complete desktop product from the upstream OpenCreator releases when that workspace is needed.

## Quick start

```bash
cd runtime/krillinai
# Copy the example configuration into an uncommitted local file in this directory.
# Configure LLM, ASR, TTS and storage credentials.
go build -o build/krillinai-cli ./cmd/cli
./build/krillinai-cli --help
```

The runtime requires Go, FFmpeg and yt-dlp. Model availability, account charges and provider limits depend on the configuration selected by the user. Obtain explicit authorization before downloading third-party media, uploading reference material, cloning a voice or submitting a paid generation task.

## Documentation

- Chinese README: [README.zh-CN.md](README.zh-CN.md)
- Upstream Chinese product documentation: [docs/zh/README.md](docs/zh/README.md)
- CLI contract: [skills/krillinai-cli/SKILL.md](skills/krillinai-cli/SKILL.md)
- Configuration example: [runtime/krillinai/config/config-example.toml](runtime/krillinai/config/config-example.toml)

## Upstream

- Repository: https://github.com/krillinai/OpenCreator
- Desktop release used for this update: v3.3.4
- License: Apache-2.0
