from __future__ import annotations

import argparse
import json
from pathlib import Path

from agents.coder_agent import CoderAgent
from agents.planner_agent import PlannerAgent
from modules.composer import Composer
from utils.file_utils import make_run_id


def demo_text() -> str:
    return (
        "请解释：什么是进程与线程？\n"
        "要求：分 3 个场景。\n"
        "场景 1：引入 CPU 与多个进程方块；\n"
        "场景 2：展示一个进程内多个线程；\n"
        "场景 3：做一个生活类比总结。"
    )


def run(text: str, render: bool, outputs_dir: str) -> None:
    planner = PlannerAgent()
    scenes = planner.plan(text)
    storyboard = [s.model_dump() for s in scenes]
    print("=== Storyboard ===")
    print(json.dumps(storyboard, ensure_ascii=False, indent=2))

    coder = CoderAgent()
    code = coder.storyboard_to_manim_code(scenes, project_title="AI Teaching Video")
    print("\n=== Manim Code (first 80 lines) ===")
    print("\n".join(code.splitlines()[:80]))

    if not render:
        return

    run_id = make_run_id()
    composer = Composer(outputs_dir=Path(outputs_dir))
    script_path = composer.save_script(code, run_id=run_id)
    scene_names = [f"Scene{s.scene_id}" for s in scenes]
    narrations = [s.narration for s in scenes]
    video_path = composer.render(
        script_path=script_path,
        scene_names=scene_names,
        narrations=narrations,
        concat=True,
    )
    print(f"\nRendered video: {video_path}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", type=str, default="", help="教学内容（自然语言）")
    ap.add_argument("--demo", action="store_true", help="运行内置 demo 文本")
    ap.add_argument("--render", action="store_true", help="调用 Manim 进行渲染")
    ap.add_argument("--outputs_dir", type=str, default="outputs", help="输出目录")
    args = ap.parse_args()

    text = args.text.strip()
    if args.demo or not text:
        text = demo_text()
    run(text=text, render=args.render, outputs_dir=args.outputs_dir)


if __name__ == "__main__":
    main()

