"""
使用 edge-tts 将旁白文本转为语音文件（做法 A：每场景单独生成后与视频混流）。
"""
from __future__ import annotations

import asyncio
from pathlib import Path


# 默认中文女声，可改为 zh-CN-YunxiNeural 等
DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"


def text_to_speech(
    text: str,
    output_path: str | Path,
    voice: str = DEFAULT_VOICE,
) -> Path:
    """
    将文本转为语音并保存为 mp3。
    text 为空或仅空白时跳过生成，不写文件。
    """
    text = (text or "").strip()
    output_path = Path(output_path)
    if not text:
        raise ValueError("TTS 文本不能为空")

    async def _run() -> None:
        import edge_tts

        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(str(output_path))

    asyncio.run(_run())
    return output_path
