from __future__ import annotations

from typing import List

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from modules.manim_templates import (
    choose_template,
    manim_file_header,
    template_boxes_cpu_processes,
    template_comparison,
    template_graph_axes,
    template_title_and_bullets,
    template_title_and_caption,
)
from modules.storyboard_schema import StoryboardScene
from utils.file_utils import env_bool
from utils.llm import get_llm


CODER_SYSTEM_PROMPT = """你是资深 Manim 工程师。
你会收到一个由系统模板生成的 Manim 脚本（可运行），以及同一场景的分镜信息。
你的任务是：在不破坏可运行性的前提下，微调代码让动画更贴合分镜。

硬性要求：
- 只输出最终完整 Python 脚本（不要 Markdown）
- 必须保留所有 Scene 类名：Scene1, Scene2, ...
- 不要引入除 manim 以外的第三方库
- 不要使用需要 LaTeX 的 Tex/Mob（优先 Text/Paragraph/几何图形）
"""

CODER_HUMAN_PROMPT = """分镜（单场景）：
{scene_json}

模板脚本（可运行）：
{template_code}

请输出微调后的完整脚本："""


class CoderAgent:
    """
    将 Storyboard 转换为 Manim 脚本。
    默认使用内置模板生成；可通过 USE_LLM_CODER=1 启用 LLM 进一步“润色”代码。
    """

    def __init__(self) -> None:
        self.use_llm = env_bool("USE_LLM_CODER", default=False)
        self.llm = get_llm() if self.use_llm else None
        self.prompt = (
            ChatPromptTemplate.from_messages([("system", CODER_SYSTEM_PROMPT), ("human", CODER_HUMAN_PROMPT)])
            if self.use_llm
            else None
        )
        self.parser = StrOutputParser() if self.use_llm else None

    def storyboard_to_manim_code(self, scenes: List[StoryboardScene], project_title: str = "AI Teaching Video") -> str:
        parts: list[str] = [manim_file_header()]
        parts.append(self._build_all_scenes_file(scenes, project_title))
        template_code = "\n\n".join(parts).strip() + "\n"

        if not self.use_llm:
            return template_code

        # 可选：用 LLM 对每个 scene 做轻量细化（保留完整脚本输出）
        refined = template_code
        for scene in scenes:
            refined = self._refine_with_llm(scene, refined)
        return refined

    def _build_all_scenes_file(self, scenes: List[StoryboardScene], project_title: str) -> str:
        out: list[str] = []
        out.append(f'PROJECT_TITLE = {project_title!r}\n')
        out.append(
            "def _split_bullets(text: str) -> list[str]:\n"
            "    # 仅用于将旁白简单拆分成要点\n"
            "    text = (text or '').replace('；', '。').replace(';', '.')\n"
            "    parts = [p.strip() for p in text.split('。') if p.strip()]\n"
            "    return parts[:6]\n"
        )

        for s in scenes:
            out.append(self._scene_class_code(s))

        out.append(
            "ALL_SCENES = [\n"
            + ",\n".join([f"    Scene{s.scene_id}" for s in scenes])
            + "\n]\n"
        )
        return "\n\n".join(out).rstrip()

    def _scene_class_code(self, scene: StoryboardScene) -> str:
        choice = choose_template(scene.visual_description, scene.animation)
        title = scene.title
        narration = scene.narration

        body = ""
        if choice.name == "boxes":
            body = template_boxes_cpu_processes(title=title, narration=narration)
        elif choice.name == "comparison":
            # 简单对比：用旁白拆出左右文本
            bullets = _split_narration_for_comparison(narration)
            body = template_comparison(
                title=title,
                left=bullets[0],
                right=bullets[1],
                left_title="对比 A",
                right_title="对比 B",
            )
        elif choice.name == "graph_axes":
            body = template_graph_axes(title=title, caption=narration)
        elif choice.name == "title_and_bullets":
            body = template_title_and_bullets(title=title, bullets=_naive_bullets(narration))
        else:
            body = template_title_and_caption(title=title, caption=narration)

        # run_time 基于 duration 做一个温和映射（不强行精确对齐）
        wait_tail = max(0.5, min(3.0, float(scene.duration) / 6.0))
        # 模板已用 join 生成，无前导空格；统一缩进 8 格
        body_block = _indent_block(body.strip(), 8)
        return (
            f"class Scene{scene.scene_id}(Scene):\n"
            f"    def construct(self):\n"
            f"        # scene: {scene.title}\n"
            f"        # visual: {scene.visual_description}\n"
            f"        # animation: {scene.animation}\n"
            + body_block
            + f"        self.wait({wait_tail:.2f})\n"
        ).rstrip()

    def _refine_with_llm(self, scene: StoryboardScene, template_code: str) -> str:
        assert self.llm and self.prompt and self.parser
        chain = self.prompt | self.llm | self.parser
        scene_json = scene.model_dump_json(indent=2)
        refined = chain.invoke({"scene_json": scene_json, "template_code": template_code})
        # 轻量兜底：避免模型输出空
        refined = (refined or "").strip()
        return refined if refined else template_code


def _indent_block(s: str, spaces: int) -> str:
    pad = " " * spaces
    lines = s.splitlines()
    return "\n".join(pad + ln if ln.strip() else ln for ln in lines) + "\n"


def _naive_bullets(narration: str) -> list[str]:
    text = (narration or "").replace("；", "。").replace(";", ".")
    parts = [p.strip() for p in text.split("。") if p.strip()]
    return parts[:6] if parts else ["关键点 1", "关键点 2"]


def _split_narration_for_comparison(narration: str) -> tuple[str, str]:
    """
    极简对比拆分：如果包含“ vs / 对比 / 以及 / 而”，则尝试拆成左右；否则平均分。
    """
    n = (narration or "").strip()
    for sep in [" vs ", "VS", "vs", "对比", "而", "以及"]:
        if sep in n:
            parts = [p.strip(" ，,。;；:：") for p in n.split(sep, 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                return parts[0], parts[1]
    # fallback
    parts = _naive_bullets(n)
    if len(parts) >= 2:
        mid = len(parts) // 2
        left = "；".join(parts[:mid]) or parts[0]
        right = "；".join(parts[mid:]) or parts[-1]
        return left, right
    return n or "要点 A", "要点 B"

