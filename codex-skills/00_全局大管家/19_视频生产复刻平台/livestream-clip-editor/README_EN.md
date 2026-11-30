<div align="center">

# 🎬 livestream-clip-editor
### Local Livestream Video Clipping Engine & AI Agent Skill for E-Commerce

**Sentence Stitching · 1.25x Pitch-Preserved Speedup · Manual EDL Selection · Optional Picture/Audio Adjustments · Local Quality Checks**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-green.svg)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-4.4%2B-red.svg)](https://ffmpeg.org/)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill%20Ready-purple.svg)](https://claude.ai/code)

[中文文档](README.md) · [Report Bug / Request Feature](https://github.com/avisii1680769-cell/livestream-clip-editor/issues)

<p align="center">
  <img src="https://raw.githubusercontent.com/avisii1680769-cell/livestream-clip-editor/a89bf4f6e593fae84f15d0f06480872ad06c2d6a/assets/demo.gif" width="260" alt="Livestream Clip Editor Demo" /><br>
  <sub>Local media workflow · Sentence stitching · 1.25x pitch-preserved speedup · Manual EDL selection · Technical output checks</sub>
</p>

</div>

---

## 💡 Overview

`livestream-clip-editor` is an open-source local workflow for assembling selected sections of livestream recordings into short clips. It combines media inspection, Chinese speech transcription, a manually edited EDL, FFmpeg rendering, and technical output checks.

The scripts reduce repetitive command-line work while leaving clip selection and final review with the operator. Optional picture/audio adjustments alter the source presentation and should be reviewed on the exported file. Metadata cleanup applies to selected fields only; it does not guarantee anonymity or platform acceptance.

---

## 🌟 Key Capabilities

1. **EDL Jump-Cut Stitching**: Use `faster-whisper` timestamps as a guide to arrange manually selected intervals; unselected sections are omitted during concatenation.
2. **1.25x Speedup with Original Pitch**: Tightens delivery pace while preserving natural human vocal timbre.
3. **Manual EDL Assembly**: Arrange selected sections in playback order; the operator decides which segments form the opening and ending.
4. **Optional Picture/Audio Adjustments (`--dedup`, `--jitter`)**: Micro-crop/scale, EQ, sharpening, and temporal noise are optional and change the rendered appearance.
5. **Selected Metadata Cleanup**: Clears several encoder/handler tags, removes SEI units, and sets the MP4 brand. This does not guarantee anonymity or platform acceptance.
6. **Technical Output Checks (`verify_output.py`)**: Checks duration, codec, pixel format, audio presence/peak, black-frame detections, stream encoder tags, and selected byte strings in the first 300 KB.

---

## 🚀 Quickstart

### 1. Requirements
- `ffmpeg` and `ffprobe` in PATH
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

### 2. Start the local WebUI (Windows)

Double-click `start_webui.bat`. On first run it creates `.venv` and installs dependencies, then opens `http://127.0.0.1:7860` in your browser.

Manual start:

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python app.py
```

The interface binds to localhost and does not enable Gradio public sharing. For large files, enter a local path; the browser file picker transfers the selected file to the local Gradio process and uses a temporary cache. The first transcription downloads the selected Whisper model. Install FFmpeg and add `ffmpeg`/`ffprobe` to PATH before use.

### 3. Five-Step CLI Pipeline
```bash
# 1. Probe media
python scripts/probe_media.py input.mp4

# 2. Transcribe speech
python scripts/transcribe.py input.mp4 trans --model small --outdir .

# 3. Create your EDL decision list (edl.json)
# 4. Render with optional picture/audio adjustments and selected metadata cleanup
python scripts/render_edit.py --src input.mp4 --edl edl.json --out output.mp4 --speed 1.25 --crf 19 --dedup --jitter

# 5. Verify technical output properties
python scripts/verify_output.py output.mp4 --target-min 55 --target-max 75 --sheet verify_sheet.jpg
```

---

## 💬 Contact & Custom Tool Development

For inquiries, technical exchange on video deduplication algorithms, or custom AI Agent / RPA tool development:

<div align="center">
  <img src="assets/wechat_contact.jpg" width="220" alt="WeChat Contact: Gabor Lu" />
  <p><b>WeChat: Gabor Lu (Dongguan, Guangdong, China)</b><br><sub>Note: Technical Exchange / Custom Development</sub></p>
</div>

---

## 📄 License

MIT License. Free and open source for everyone!
