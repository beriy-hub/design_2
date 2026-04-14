from __future__ import annotations

import json
import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agents.coder_agent import CoderAgent
from agents.planner_agent import PlannerAgent
from modules.composer import Composer, ComposerError
from utils.file_utils import make_run_id


st.set_page_config(page_title="AI Teaching Video Generator", layout="wide")


def _init_state() -> None:
    ss = st.session_state
    ss.setdefault("teaching_text", _default_demo_text())
    ss.setdefault("storyboard", None)
    ss.setdefault("manim_code", None)
    ss.setdefault("run_id", make_run_id())
    ss.setdefault("video_path", None)


def _default_demo_text() -> str:
    return (
        "请用通俗的方式讲解：什么是进程（Process）与线程（Thread），它们的区别是什么？\n"
        "要求：用 2~4 个场景拆分，画面中展示 CPU、多个进程方块，以及进程内的线程。\n"
        "最后给一个生活类比帮助记忆。"
    )


def main() -> None:
    _init_state()
    ss = st.session_state

    st.title("AI Teaching Video Generator (Manim 多智能体)")
    st.caption("输入教学内容 → 生成分镜 → 生成 Manim 代码 → 渲染视频 → 预览")

    with st.sidebar:
        st.subheader("运行配置")
        quality = st.selectbox("Manim 质量 (-q)", options=["l", "m", "h", "k"], index=0)
        resolution = st.selectbox("分辨率 (-r)", options=["854,480", "1280,720", "1920,1080"], index=1)
        concat = st.toggle("多场景拼接（需要 FFmpeg）", value=True)
        st.text_input("Run ID（输出目录名）", key="run_id")
        st.divider()
        st.markdown(
            "- **环境变量**：`OPENAI_API_KEY`（必需）\n"
            "- **模型**：`OPENAI_MODEL`（可选）\n"
            "- **可选代码润色**：`USE_LLM_CODER=1`\n"
            "- **Manim 命令**：`MANIM_CMD`（可选）\n"
            "- **FFmpeg 命令**：`FFMPEG_CMD`（可选）"
        )

    col_left, col_right = st.columns([1.0, 1.0], gap="large")

    with col_left:
        st.subheader("1) 输入教学内容")
        ss.teaching_text = st.text_area("Teaching content", value=ss.teaching_text, height=240)

        c1, c2, c3 = st.columns([1, 1, 1])
        with c1:
            if st.button("Generate Storyboard", type="primary", use_container_width=True):
                try:
                    planner = PlannerAgent()
                    scenes = planner.plan(ss.teaching_text)
                    ss.storyboard = [s.model_dump() for s in scenes]
                    ss.manim_code = None
                    ss.video_path = None
                except Exception as e:
                    st.error(f"生成分镜失败：{e}")

        with c2:
            if st.button("Generate Manim Code", use_container_width=True):
                if not ss.storyboard:
                    st.warning("请先生成 storyboard。")
                else:
                    try:
                        coder = CoderAgent()
                        # storyboard 是 list[dict]，这里直接重建 StoryboardScene
                        from modules.storyboard_schema import StoryboardScene

                        scenes = [StoryboardScene(**d) for d in ss.storyboard]
                        ss.manim_code = coder.storyboard_to_manim_code(scenes)
                        ss.video_path = None
                    except Exception as e:
                        st.error(f"生成代码失败：{e}")

        with c3:
            if st.button("Render Video", use_container_width=True):
                if not ss.manim_code:
                    st.warning("请先生成 Manim 代码。")
                else:
                    try:
                        composer = Composer(outputs_dir=Path("outputs"))
                        script_path = composer.save_script(ss.manim_code, run_id=ss.run_id)
                        # 场景名与旁白：与 storyboard 一一对应，用于做法 A（每场景 TTS 后混流再拼接）
                        scenes = [f"Scene{d['scene_id']}" for d in ss.storyboard] if ss.storyboard else ["Scene1"]
                        narrations = [d.get("narration", "") for d in ss.storyboard] if ss.storyboard else []
                        video_path = composer.render(
                            script_path=script_path,
                            scene_names=scenes,
                            narrations=narrations,
                            quality=quality,
                            resolution=resolution,
                            preview=False,
                            concat=concat,
                        )
                        ss.video_path = str(video_path)
                        st.success(f"渲染完成：{video_path}")
                    except ComposerError as e:
                        st.error(str(e))
                    except Exception as e:
                        st.error(f"渲染失败：{e}")

        st.subheader("2) Storyboard JSON")
        if ss.storyboard:
            st.code(json.dumps(ss.storyboard, ensure_ascii=False, indent=2), language="json")
        else:
            st.info("尚未生成。")

        st.subheader("3) Manim Code")
        if ss.manim_code:
            st.code(ss.manim_code, language="python")
        else:
            st.info("尚未生成。")

    with col_right:
        st.subheader("4) 视频预览")
        if ss.video_path and Path(ss.video_path).exists():
            st.video(ss.video_path)
            st.caption(f"文件：{ss.video_path}")
        else:
            st.info("尚未渲染视频或文件不存在。")


if __name__ == "__main__":
    main()

