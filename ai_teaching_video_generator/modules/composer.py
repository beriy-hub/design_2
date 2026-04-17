from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Iterable, Optional

from utils.file_utils import ensure_dir, make_run_id, slugify, write_text
from utils.tts import text_to_speech


class ComposerError(RuntimeError):
    pass


class Composer:
    """
    负责：
    - 将生成的 Manim 脚本保存到 outputs/
    - 通过 subprocess 调用 Manim 渲染为 mp4
    - 可选使用 FFmpeg 拼接多个场景
    """

    def __init__(self, outputs_dir: str | Path = "outputs") -> None:
        self.outputs_dir = Path(outputs_dir)

    def save_script(self, manim_code: str, run_id: Optional[str] = None) -> Path:
        run_id = run_id or make_run_id()
        run_dir = ensure_dir(self.outputs_dir / run_id)
        script_path = run_dir / "manim_script.py"
        write_text(script_path, manim_code)
        return script_path

    def render(
        self,
        script_path: str | Path,
        scene_names: Optional[Iterable[str]] = None,
        narrations: Optional[Iterable[str]] = None,
        quality: str = "l",
        resolution: str = "1280,720",
        preview: bool = False,
        concat: bool = True,
    ) -> Path:
        """
        渲染场景，返回最终视频路径。

        - narrations: 与 scene_names 一一对应的旁白文本；若提供则用 edge-tts 生成语音并混入该场景视频（做法 A）
        - quality: Manim CLI 的 -q 参数（l/m/h/k），默认 low（l）
        - resolution: -r 参数，例如 "1280,720"
        - concat: 多场景时是否 ffmpeg 拼接
        """
        script_path = Path(script_path)
        if not script_path.exists():
            raise ComposerError(f"脚本不存在: {script_path}")

        run_dir = script_path.parent
        media_dir = ensure_dir(run_dir / "media")
        tmp_dir = ensure_dir(run_dir / "tmp")
        manim_cmd = os.getenv("MANIM_CMD") or "manim"

        scenes = list(scene_names) if scene_names else []
        if not scenes:
            scenes = ["Scene1"]
        narrations_list = list(narrations) if narrations else []

        rendered_paths: list[Path] = []
        for i, scene in enumerate(scenes):
            cmd = [
                manim_cmd,
                "-q",
                quality,
                "-r",
                resolution,
                "--media_dir",
                str(media_dir),
            ]
            if preview:
                cmd.append("-p")
            cmd += [str(script_path), scene]

            try:
                subprocess.run(cmd, check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as e:
                msg = (e.stderr or e.stdout or "").strip()
                raise ComposerError(f"Manim 渲染失败（{scene}）：{msg}") from e

            mp4 = _find_latest_scene_mp4(media_dir, scene)
            if not mp4:
                raise ComposerError(f"未找到渲染输出视频（{scene}）。media_dir={media_dir}")

            # 做法 A：若有该场景的旁白，则 TTS 生成音频并混流后再参与拼接
            narration_text = narrations_list[i].strip() if i < len(narrations_list) else ""
            if narration_text:
                try:
                    audio_path = tmp_dir / f"{scene}_narration.mp3"
                    text_to_speech(narration_text, audio_path)
                    muxed_path = tmp_dir / f"{scene}_with_audio.mp4"
                    _mux_video_audio(mp4, audio_path, muxed_path)
                    rendered_paths.append(muxed_path)
                except Exception:
                    rendered_paths.append(mp4)
            else:
                rendered_paths.append(mp4)

        if len(rendered_paths) == 1 or not concat:
            return rendered_paths[0]

        final_path = run_dir / f"{slugify(script_path.stem)}_final.mp4"
        _concat_videos_ffmpeg(rendered_paths, final_path)
        return final_path


def _mux_video_audio(video_path: Path, audio_path: Path, out_path: Path) -> None:
    """将视频与音频混流为带音轨的 mp4，必要时冻结末帧以覆盖完整旁白。"""
    ffmpeg = os.getenv("FFMPEG_CMD") or "ffmpeg"
    cmd = [
        ffmpeg,
        "-y",
        "-i",
        str(video_path.resolve()),
        "-i",
        str(audio_path.resolve()),
        "-filter_complex",
        # 若音频长于视频，克隆最后一帧补足画面，避免旁白被截断。
        "[0:v]tpad=stop_mode=clone:stop_duration=600[v]",
        "-map",
        "[v]",
        "-map",
        "1:a",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-shortest",
        str(out_path.resolve()),
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        msg = (e.stderr or e.stdout or "").strip()
        raise ComposerError(f"音视频混流失败：{msg}") from e


def _find_latest_scene_mp4(media_dir: Path, scene_name: str) -> Optional[Path]:
    """
    Manim 输出路径形如：
    media/videos/<script_stem>/<quality>/<SceneName>.mp4
    这里用 glob 做稳健查找（不同 manim 版本/质量目录命名可能略有差异）。
    """
    candidates = list(media_dir.glob(f"**/{scene_name}.mp4"))
    if not candidates:
        return None
    return max(candidates, key=lambda p: p.stat().st_mtime)


def _concat_videos_ffmpeg(video_paths: list[Path], out_path: Path) -> None:
    ffmpeg = os.getenv("FFMPEG_CMD") or "ffmpeg"
    tmp_dir = ensure_dir(out_path.parent / "tmp")
    list_file = tmp_dir / "concat_list.txt"
    # 必须写绝对路径并用正斜杠，否则 FFmpeg 会按“列表文件所在目录”解析成错误路径
    abs_paths = [str(Path(p).resolve()).replace("\\", "/") for p in video_paths]
    content = "\n".join([f"file '{path}'" for path in abs_paths]) + "\n"
    write_text(list_file, content)

    cmd = [
        ffmpeg,
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(list_file.resolve()),
        "-c",
        "copy",
        str(out_path.resolve()),
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        msg = (e.stderr or e.stdout or "").strip()
        raise ComposerError(f"FFmpeg 拼接失败：{msg}") from e

