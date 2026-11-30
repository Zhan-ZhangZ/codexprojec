#!/usr/bin/env python3
"""Local Gradio UI for the livestream clip editor CLI tools."""
from __future__ import annotations

import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Iterator

import gradio as gr


ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"
OUTPUT_DIR = ROOT / "outputs"
CONTACT_IMAGE = ROOT / "assets" / "wechat_contact.jpg"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def _windows_path(path: Path) -> str:
    """Use a subprocess-friendly path on Windows and POSIX systems."""
    return path.resolve().as_posix()


def _ensure_output_dir() -> None:
    """输出目录可能在使用期间被清理，每次写入前重新确保存在。"""
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(f"无法创建输出目录 {OUTPUT_DIR}：{exc}") from exc


def _safe_stem(name: str, *, max_length: int = 60) -> str:
    """Windows 文件名不能以点结尾，且需控制长度以给时间戳留位置。"""
    stem = re.sub(r"[^\w.-]+", "_", name, flags=re.UNICODE)
    stem = stem.strip(" ._")
    stem = stem.rstrip(".")
    return stem[:max_length] or "livestream"


def _resolve_media(path_text: str | None, uploaded_path: Any) -> Path:
    raw = (path_text or "").strip()
    if not raw and uploaded_path:
        raw = str(uploaded_path)
    if not raw:
        raise ValueError("请先填写本机视频路径，或选择一个视频文件。")

    media = Path(raw).expanduser().resolve()
    if not media.is_file():
        raise ValueError(f"找不到视频文件：{media}")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("未找到 ffmpeg 或 ffprobe。请先安装 FFmpeg 并加入系统 PATH。")

    probe = _run_capture([
        shutil.which("ffprobe") or "ffprobe",
        "-v", "error",
        "-show_entries", "stream=codec_type",
        "-of", "json",
        _windows_path(media),
    ])
    if probe.returncode != 0:
        raise RuntimeError(probe.stderr.strip() or "ffprobe 无法读取该文件。")
    try:
        stream_types = {stream.get("codec_type") for stream in json.loads(probe.stdout).get("streams", [])}
    except (json.JSONDecodeError, AttributeError, TypeError) as exc:
        raise RuntimeError("ffprobe 没有返回有效的媒体流信息。") from exc
    if "video" not in stream_types or "audio" not in stream_types:
        raise ValueError("输入文件必须同时包含视频流和音频流。")
    return media


def _make_tag(stem: str) -> str:
    tag = re.sub(r"[^\w.-]+", "_", stem, flags=re.UNICODE).strip("._")
    return tag[:80] or "livestream"


def _run_capture(command: list[str]) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env=env,
    )


def _stream_command(command: list[str]) -> Iterator[tuple[str, int | None]]:
    """Yield subprocess output lines and a final return code without using a shell."""
    popen_options: dict[str, Any] = {}
    if os.name == "nt":
        popen_options["creationflags"] = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    else:
        popen_options["start_new_session"] = True
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    process = subprocess.Popen(
        command,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
        env=env,
        **popen_options,
    )
    assert process.stdout is not None
    try:
        for line in process.stdout:
            yield line.rstrip("\r\n"), None
        yield "", process.wait()
    finally:
        if process.poll() is None:
            if os.name == "nt":
                try:
                    subprocess.run(
                        ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                        capture_output=True,
                        check=False,
                    )
                except OSError:
                    process.terminate()
            else:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except OSError:
                    process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        process.stdout.close()


def _probe_duration(media: Path) -> float:
    result = _run_capture([
        shutil.which("ffprobe") or "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        _windows_path(media),
    ])
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe 读取时长失败。")
    try:
        return float(result.stdout.strip())
    except ValueError as exc:
        raise RuntimeError("ffprobe 没有返回有效的视频时长。") from exc


def _parse_edl(edl_text: str) -> tuple[dict[str, Any], list[tuple[float, float]]]:
    try:
        document = json.loads(edl_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"EDL JSON 格式错误：第 {exc.lineno} 行，第 {exc.colno} 列：{exc.msg}") from exc

    if isinstance(document, dict):
        raw_edl = document.get("edl")
    else:
        raw_edl = document
        document = {"edl": raw_edl}

    if not isinstance(raw_edl, list) or not raw_edl:
        raise ValueError("EDL 必须是非空数组，或包含非空 edl 数组的 JSON 对象。")

    segments: list[tuple[float, float]] = []
    for index, item in enumerate(raw_edl, start=1):
        if isinstance(item, dict):
            if "start" not in item or "end" not in item:
                raise ValueError(f"第 {index} 段对象须包含 start 和 end。")
            values = (item["start"], item["end"])
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            values = (item[0], item[1])
        else:
            raise ValueError(f"第 {index} 段格式无效，应为 [start, end] 或包含 start/end 的对象。")

        if any(isinstance(value, bool) for value in values):
            raise ValueError(f"第 {index} 段时间必须是数值，不能是布尔值。")
        try:
            start, end = float(values[0]), float(values[1])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"第 {index} 段时间格式无效，应为数字。") from exc
        if not math.isfinite(start) or not math.isfinite(end) or start < 0 or end <= start:
            raise ValueError(f"第 {index} 段无效：时间须为有限数值，开始时间不小于 0，结束时间大于开始时间。")
        segments.append((start, end))
    return document, segments


def _validate_edl_document(
    document: dict[str, Any],
    segments: list[tuple[float, float]],
    media_duration: float,
    speed_value: float,
    target_min: float,
    target_max: float,
) -> str:
    if not math.isfinite(media_duration) or media_duration <= 0:
        raise ValueError("素材时长无效。")
    if not math.isfinite(speed_value) or not 0.5 <= speed_value <= 2.0:
        raise ValueError("变速范围为 0.5x–2.0x。")
    if (
        not math.isfinite(target_min)
        or not math.isfinite(target_max)
        or target_min <= 0
        or target_max < target_min
    ):
        raise ValueError("目标时长范围无效。")

    for index, (start, end) in enumerate(segments, start=1):
        if end > media_duration:
            raise ValueError(
                f"第 {index} 段结束于 {end:.2f}s，超过素材时长 {media_duration:.2f}s。"
            )

    raw_duration = sum(end - start for start, end in segments)
    final_duration = raw_duration / speed_value
    target_note = "在目标范围内" if target_min <= final_duration <= target_max else "超出目标范围，请检查选段或速度"
    title = document.get("name", "未命名切片")
    return (
        f"EDL 校验通过：{title}\n"
        f"片段数：{len(segments)}\n"
        f"原片合计：{raw_duration:.2f}s\n"
        f"速度：{speed_value:.2f}x\n"
        f"预计成片：{final_duration:.2f}s（目标 {target_min:g}–{target_max:g}s，{target_note}）"
    )


def inspect_media(
    path_text: str,
    uploaded_path: Any,
    interval: float,
) -> tuple[str, str | None, str]:
    try:
        media = _resolve_media(path_text, uploaded_path)
        if interval < 1 or interval > 120:
            raise ValueError("联系表抽帧间隔须在 1–120 秒之间。")

        tag = _make_tag(media.stem)
        _ensure_output_dir()
        sheet_path = OUTPUT_DIR / f"{_safe_stem(tag)}_contact_{time.strftime('%Y%m%d_%H%M%S')}.jpg"
        probe = _run_capture([
            sys.executable,
            str(SCRIPTS / "probe_media.py"),
            _windows_path(media),
        ])
        if probe.returncode != 0:
            raise RuntimeError(probe.stderr.strip() or probe.stdout.strip() or "素材探测失败。")

        sheet = _run_capture([
            sys.executable,
            str(SCRIPTS / "contact_sheet.py"),
            _windows_path(media),
            _windows_path(sheet_path),
            "--interval", str(interval),
        ])
        if sheet.returncode != 0:
            raise RuntimeError(sheet.stderr.strip() or sheet.stdout.strip() or "联系表生成失败。")

        return (
            probe.stdout.strip(),
            str(sheet_path),
            f"素材：{media}\n勘察完成。联系表已保存到：{sheet_path}",
        )
    except Exception as exc:
        return "", None, f"勘察失败：{exc}"


def transcribe_media(
    path_text: str,
    uploaded_path: Any,
    model_name: str,
) -> Iterator[tuple[str, list[list[Any]], str | None, str | None]]:
    try:
        media = _resolve_media(path_text, uploaded_path)
        tag = f"{_make_tag(media.stem)}_transcript_{time.strftime('%Y%m%d_%H%M%S')}"
        command = [
            sys.executable, "-u", str(SCRIPTS / "transcribe.py"),
            _windows_path(media), tag,
            "--model", model_name,
            "--outdir", _windows_path(OUTPUT_DIR),
        ]
        log_lines = [f"开始转写：{media}", f"模型：{model_name}（CPU int8）"]
        yield "\n".join(log_lines), [], None, None

        return_code: int | None = None
        for line, status in _stream_command(command):
            if status is not None:
                return_code = status
                break
            if line:
                log_lines.append(line)
                if len(log_lines) > 600:
                    log_lines = log_lines[-600:]
                yield "\n".join(log_lines), [], None, None

        if return_code != 0:
            raise RuntimeError("转写进程失败；请查看日志末尾并检查模型下载、FFmpeg 和可用内存。")

        _ensure_output_dir()
        json_path = OUTPUT_DIR / f"{tag}.json"
        txt_path = OUTPUT_DIR / f"{tag}.txt"
        transcript = json.loads(json_path.read_text(encoding="utf-8"))
        rows = [
            [False, float(segment["start"]), float(segment["end"]), str(segment["text"])]
            for segment in transcript
        ]
        log_lines.append(f"\n转写完成：{len(rows)} 段。勾选需要的句段后，可在下一步生成 EDL。")
        yield "\n".join(log_lines), rows, str(json_path), str(txt_path)
    except Exception as exc:
        current_log = locals().get("log_lines", [])
        current_log.append(f"转写失败：{exc}")
        yield "\n".join(current_log), [], None, None


def build_edl(
    rows: Any,
    path_text: str,
    uploaded_path: Any,
    speed_value: float,
    dedup_enabled: bool,
    target_min: float,
    target_max: float,
) -> tuple[str, str]:
    try:
        media = _resolve_media(path_text, uploaded_path)
        if hasattr(rows, "tolist"):
            rows = rows.tolist()
        if rows is None:
            raise ValueError("转写表格为空；先运行语音转写。")

        segments = []
        for row in rows:
            if not isinstance(row, (list, tuple)) or len(row) < 3:
                continue
            selected = row[0]
            if selected is True or str(selected).strip().lower() in {"true", "1", "yes", "是"}:
                segments.append([round(float(row[1]), 2), round(float(row[2]), 2)])

        if not segments:
            raise ValueError("请先在转写表格第一列勾选至少一个片段。")

        document = {
            "name": f"{_make_tag(media.stem)}_clip",
            "speed": float(speed_value),
            "dedup": bool(dedup_enabled),
            "edl": segments,
        }
        text = json.dumps(document, ensure_ascii=False, indent=2)
        duration = _probe_duration(media)
        status = _validate_edl_document(
            document, [(start, end) for start, end in segments], duration,
            float(speed_value), float(target_min), float(target_max),
        )
        return text, status
    except Exception as exc:
        return "", f"生成 EDL 失败：{exc}"


def validate_edl(
    path_text: str,
    uploaded_path: Any,
    edl_text: str,
    speed_value: float,
    target_min: float,
    target_max: float,
) -> str:
    try:
        media = _resolve_media(path_text, uploaded_path)
        document, segments = _parse_edl(edl_text)
        duration = _probe_duration(media)
        return _validate_edl_document(
            document, segments, duration, float(speed_value),
            float(target_min), float(target_max),
        )
    except Exception as exc:
        return f"EDL 校验失败：{exc}"


def _output_file(name: str, media: Path) -> Path:
    cleaned = (name or "").strip()
    if not cleaned:
        cleaned = f"{_make_tag(media.stem)}_clip_{time.strftime('%Y%m%d_%H%M%S')}.mp4"
    if Path(cleaned).name != cleaned or "\\" in cleaned or "/" in cleaned:
        raise ValueError("输出文件名只能包含文件名，不能包含目录路径。")
    cleaned = re.sub(r"[^\w.()\- ]+", "_", cleaned, flags=re.UNICODE).strip(" .")
    if not cleaned:
        raise ValueError("输出文件名无效。")
    if Path(cleaned).suffix.lower() != ".mp4":
        cleaned += ".mp4"
    _ensure_output_dir()
    return OUTPUT_DIR / cleaned


def render_and_verify(
    path_text: str,
    uploaded_path: Any,
    edl_text: str,
    speed_value: float,
    crf_value: int,
    dedup_enabled: bool,
    jitter_enabled: bool,
    target_min: float,
    target_max: float,
    output_name: str,
) -> Iterator[tuple[str, str, str | None, str | None, str, str | None]]:
    log_lines: list[str] = []
    output_path: Path | None = None
    output_started = False
    render_complete = False
    try:
        media = _resolve_media(path_text, uploaded_path)
        document, segments = _parse_edl(edl_text)
        duration = _probe_duration(media)
        speed = float(speed_value)
        preflight = _validate_edl_document(
            document, segments, duration, speed, float(target_min), float(target_max)
        )
        output_path = _output_file(output_name, media)
        if output_path.exists():
            raise FileExistsError(f"输出文件已存在，为避免覆盖请换一个文件名：{output_path.name}")
        if not math.isfinite(float(crf_value)) or not 0 <= int(crf_value) <= 51:
            raise ValueError("CRF 必须在 0–51 之间。")
        _ensure_output_dir()
        sheet_path = OUTPUT_DIR / f"{_safe_stem(output_path.stem)}_qa_{time.strftime('%Y%m%d_%H%M%S')}.jpg"
        edl_path = OUTPUT_DIR / f".edl_{uuid.uuid4().hex}.json"
        document["speed"] = speed
        document["dedup"] = bool(dedup_enabled)
        edl_path.write_text(json.dumps(document, ensure_ascii=False, indent=2), encoding="utf-8")

        command = [
            sys.executable, "-u", str(SCRIPTS / "render_edit.py"),
            "--src", _windows_path(media),
            "--edl", _windows_path(edl_path),
            "--out", _windows_path(output_path),
            "--speed", str(speed),
            "--crf", str(int(crf_value)),
        ]
        if dedup_enabled:
            command.append("--dedup")
        if jitter_enabled:
            if not dedup_enabled:
                raise ValueError("矩阵微抖动需要同时启用可选画面/音频处理。")
            command.append("--jitter")

        log_lines.extend([preflight, f"\n开始渲染：{output_path}"])
        yield "\n".join(log_lines), "渲染中…", None, None, "", None

        output_started = True
        return_code: int | None = None
        for line, status in _stream_command(command):
            if status is not None:
                return_code = status
                break
            if line:
                log_lines.append(line)
                if len(log_lines) > 500:
                    log_lines = log_lines[-500:]
                yield "\n".join(log_lines), "渲染中…", None, None, "", None

        if return_code != 0 or not output_path.is_file():
            raise RuntimeError("渲染进程失败；请确认 FFmpeg 支持 libx264，并检查日志。")
        render_complete = True

        log_lines.append("\n渲染完成，开始运行自动质检…")
        yield "\n".join(log_lines), "渲染完成，质检中…", str(output_path), str(output_path), "质检执行中…", None

        verify_command = [
            sys.executable, "-u", str(SCRIPTS / "verify_output.py"),
            _windows_path(output_path),
            "--target-min", str(float(target_min)),
            "--target-max", str(float(target_max)),
            "--sheet", _windows_path(sheet_path),
        ]
        verify_result = _run_capture(verify_command)
        report = verify_result.stdout.strip()
        if verify_result.stderr.strip():
            report = f"{report}\n\n{verify_result.stderr.strip()}".strip()
        # verify_output.py 某些分支可能以非 ASCII 路径触发编码告警，单独提示，不混入质检结论
        if "UnicodeEncodeError" in report:
            report = report[report.index("ERROR:"):] if "ERROR:" in report else report
            report = f"{report}\n（终端编码告警不影响上面列出的质检项结果）"
        passed = verify_result.returncode == 0
        state = "质检全部通过。仍需打开联系表人工确认片段内容和末尾画面。" if passed else "质检未全部通过，请根据下方报告调整后重渲染。"
        log_lines.append(f"\n{state}")
        yield (
            "\n".join(log_lines), state, str(output_path), str(output_path), report,
            str(sheet_path) if sheet_path.is_file() else None,
        )
    except Exception as exc:
        log_lines.append(f"\n处理失败：{exc}")
        retained_output = str(output_path) if render_complete and output_path and output_path.is_file() else None
        yield "\n".join(log_lines), f"失败：{exc}", retained_output, retained_output, "", None
    finally:
        if output_started and not render_complete and output_path and output_path.is_file():
            try:
                output_path.unlink()
            except OSError:
                pass
        if "edl_path" in locals():
            try:
                edl_path.unlink(missing_ok=True)
            except OSError:
                pass


def _environment_summary() -> str:
    missing = [tool for tool in ("ffmpeg", "ffprobe") if not shutil.which(tool)]
    if missing:
        return f"⚠️ 未检测到：{', '.join(missing)}。请安装 FFmpeg 并加入 PATH，然后重启界面。"
    return "✅ 已检测到 ffmpeg 和 ffprobe。素材处理在本机执行；不要公开分享此服务。"


_THEME = gr.themes.Soft()
_CSS = """
.app-header {text-align: center; padding: 0.5rem 0 1rem;}
.step-card {border-radius: 12px;}
.small-note {opacity: 0.78; font-size: 0.92rem;}
"""

with gr.Blocks(title="直播切片本地工作台") as demo:
    gr.Markdown(
        "# 🎬 直播切片 · 本地工作台\n"
        "从素材探测、转写和人工选段，到渲染与自动质检。文件默认保存在项目 `outputs/`。",
        elem_classes="app-header",
    )
    gr.Markdown(_environment_summary(), elem_id="environment-status")

    with gr.Row():
        source_path = gr.Textbox(
            label="本机视频路径（推荐大文件使用）",
            placeholder=r"例如：D:\直播素材\今日直播.mp4",
            scale=3,
        )
        source_upload = gr.File(
            label="选择视频文件（会传到本机界面进程）",
            file_count="single",
            file_types=["video"],
            type="filepath",
            scale=2,
        )
    gr.Markdown(
        "路径输入模式直接读取本机文件。文件选择模式会通过 localhost 传到本机 Gradio 进程并使用临时缓存，"
        "处理过程不会上传到远端服务器。",
        elem_classes="small-note",
    )
    gr.Markdown(f"**输出目录：** `{OUTPUT_DIR}`")

    with gr.Tabs():
        with gr.Tab("01 · 素材勘察"):
            with gr.Row():
                interval = gr.Slider(1, 120, value=10, step=1, label="联系表抽帧间隔（秒）")
                inspect_button = gr.Button("探测素材并生成联系表", variant="primary")
            inspect_status = gr.Markdown()
            media_info = gr.Code(label="素材探测结果", language="json", lines=14)
            contact_sheet = gr.Image(label="素材联系表", type="filepath")
            inspect_button.click(
                inspect_media,
                inputs=[source_path, source_upload, interval],
                outputs=[media_info, contact_sheet, inspect_status],
            )

        with gr.Tab("02 · 转写与选段"):
            with gr.Row():
                model_name = gr.Dropdown(
                    ["tiny", "base", "small", "medium", "large-v3"],
                    value="small",
                    label="Whisper 模型",
                )
                transcribe_button = gr.Button("开始语音转写", variant="primary")
            transcribe_log = gr.Textbox(label="转写日志", lines=8, max_lines=18, interactive=False)
            transcript_table = gr.Dataframe(
                headers=["选中", "开始秒", "结束秒", "转写文本"],
                datatype=["bool", "number", "number", "str"],
                type="array",
                value=[],
                interactive=True,
                wrap=True,
                max_height=460,
                label="勾选需要的句段；可编辑起止时间和文本",
            )
            with gr.Row():
                transcript_json_file = gr.File(label="transcript.json")
                transcript_txt_file = gr.File(label="transcript.txt")
            transcribe_button.click(
                transcribe_media,
                inputs=[source_path, source_upload, model_name],
                outputs=[transcribe_log, transcript_table, transcript_json_file, transcript_txt_file],
            )
            gr.Markdown(
                "转写是候选文本和时间戳，价格、尺码、商品信息和断句请人工核对。首次加载模型需要网络下载，"
                "长视频转写会占用较多内存。",
                elem_classes="small-note",
            )

        with gr.Tab("03 · EDL 剪辑决策"):
            with gr.Row():
                speed = gr.Slider(0.5, 2.0, value=1.25, step=0.05, label="整体速度")
                dedup = gr.Checkbox(value=False, label="启用可选画面/音频微调")
            build_edl_button = gr.Button("从勾选句段生成 EDL")
            edl_json = gr.Code(
                label="EDL JSON（可直接编辑）",
                language="json",
                lines=16,
                value="",
            )
            with gr.Row():
                target_min = gr.Number(value=55, label="目标最短时长（秒）", precision=1)
                target_max = gr.Number(value=75, label="目标最长时长（秒）", precision=1)
                validate_button = gr.Button("校验 EDL")
            edl_status = gr.Markdown()
            build_edl_button.click(
                build_edl,
                inputs=[transcript_table, source_path, source_upload, speed, dedup, target_min, target_max],
                outputs=[edl_json, edl_status],
            )
            validate_button.click(
                validate_edl,
                inputs=[source_path, source_upload, edl_json, speed, target_min, target_max],
                outputs=[edl_status],
            )

        with gr.Tab("04 · 渲染与质检"):
            with gr.Row():
                crf = gr.Slider(15, 28, value=19, step=1, label="画质 CRF（数值越低，文件越大）")
                jitter = gr.Checkbox(value=False, label="每次渲染随机微调参数（需同时启用微调）")
                output_name = gr.Textbox(label="输出文件名", placeholder="留空则按素材名自动命名")
            render_button = gr.Button("渲染并自动质检", variant="primary")
            render_status = gr.Markdown()
            render_log = gr.Textbox(label="渲染日志", lines=9, max_lines=24, interactive=False)
            with gr.Row():
                output_video = gr.Video(label="成片预览")
                output_file = gr.File(label="下载成片")
            verify_report = gr.Textbox(label="质检报告", lines=14, max_lines=28, interactive=False)
            qa_sheet = gr.Image(label="质检联系表（需人工确认末尾画面）", type="filepath")
            render_button.click(
                render_and_verify,
                inputs=[
                    source_path, source_upload, edl_json, speed, crf, dedup, jitter,
                    target_min, target_max, output_name,
                ],
                outputs=[render_log, render_status, output_video, output_file, verify_report, qa_sheet],
            )
            gr.Markdown(
                "质检检查时长、编码、像素格式、黑帧、音频峰值、流级 encoder 标签，并扫描文件头前 300 KB 的特定字串。"
                "它不判断平台审核、版权、内容准确性或色差。",
                elem_classes="small-note",
            )

    with gr.Accordion("关于与联系方式", open=False):
        gr.Markdown(
            "本工具在本机调用现有 FFmpeg / faster-whisper 脚本。处理参数会改变素材，"
            "请确认素材授权、商品信息准确，并遵守发布平台规则。"
        )
        if CONTACT_IMAGE.is_file():
            gr.Image(value=str(CONTACT_IMAGE), label="技术交流与定制开发", height=220)
        else:
            gr.Markdown("作者联系方式图片未找到。")


if __name__ == "__main__":
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    allowed_paths = [str(OUTPUT_DIR.resolve())]
    if CONTACT_IMAGE.is_file():
        allowed_paths.append(str(CONTACT_IMAGE.resolve()))
    demo.queue().launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        inbrowser=True,
        show_error=True,
        allowed_paths=allowed_paths,
        theme=_THEME,
        css=_CSS,
    )
