from __future__ import annotations

import ast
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


CODER_SYSTEM_PROMPT = """你是资深 Manim 工程师和动画导演。
你将根据 storyboard 直接创作“可运行、简约几何风、节奏清晰”的 Manim 脚本。

硬性要求（必须满足）：
1) 只输出完整 Python 脚本，不要输出 Markdown、注释性解释、代码围栏。
2) 仅允许 `from manim import *`，不要引入 manim 以外第三方库。
3) 必须为每个 scene_id 生成同名类：`class Scene{{scene_id}}(Scene):`，不可缺失、不可重命名。
4) 每个 Scene 都必须实现 `construct(self)`，并包含至少 3 次 `self.play(...)` 动画调用。
5) 不要使用需要 LaTeX 依赖的 `Tex/MathTex`，优先使用 `Text/Paragraph/VGroup/几何图形`。
6) 代码必须可被 Python 语法解析（语法正确）。
7) 颜色常量只能使用 Manim 常见内置常量，例如：
   WHITE, BLACK, GRAY, BLUE, BLUE_E, BLUE_D, GREEN, YELLOW, ORANGE, RED, TEAL, PURPLE, PINK。
   禁止使用不存在的颜色名（如 DEEP_BLUE）。
8) 仅使用简约几何元素：
   Circle, Rectangle, RoundedRectangle, Square, Line, Arrow, Dot, Text, Paragraph, VGroup。
9) 动画仅使用基础可控动作：
   FadeIn, FadeOut, Create, Write, Transform, Indicate, GrowArrow, MoveAlongPath。
10) `Create(...)` 只能作用于单个 VMobject，不可用于 Python 列表；若有多个对象，必须使用 VGroup。

画面与节奏要求：
- 按 storyboard 的 `visual_description` 设计画面元素布局；
- 按 `animation` 设计动画方式（出现、移动、强调、对比、流程等）；
- 将 `narration` 融入画面文本和镜头节奏；
- 结合 `duration` 粗略控制每个场景时长，避免过快或过慢；
- 风格要教学化、信息层级清晰，避免写实拟物或复杂电影化镜头。"""

CODER_HUMAN_PROMPT = """项目标题：
{project_title}

Storyboard(JSON)：
{storyboard_json}

请直接生成完整 Manim 脚本。"""

CODER_REPAIR_SYSTEM_PROMPT = """你是 Python/Manim 代码修复器。
你将收到“有问题的 Manim 脚本”和目标 scene id 列表，请最小修改并返回完整脚本。

必须满足：
1) 仅输出完整 Python 脚本，不要 Markdown。
2) 保留并补齐以下类名：{required_scene_classes}
3) 只允许 `from manim import *`，不引入第三方库。
4) 不使用 Tex/MathTex。
5) 每个 Scene 类必须有 construct(self) 且包含动画调用。
6) 保证 Python 语法正确。
7) 修复所有不存在的颜色常量，改为可用颜色（如 BLUE_E、BLUE_D、TEAL、GRAY）。
8) 修复所有 `Create(list_var)` 用法：将列表先封装为 `VGroup(*list_var)` 后再动画。"""

CODER_REPAIR_HUMAN_PROMPT = """目标 scene id 列表：
{scene_ids}

当前脚本：
{bad_code}

请输出修复后的完整脚本。"""


class CoderAgent:
    """
    将 Storyboard 转换为 Manim 脚本。
    默认使用内置模板生成；
    可通过 USE_LLM_CODER=1 启用 LLM 按 storyboard 直接生成更生动的完整脚本。
    """

    def __init__(self) -> None:
        self.use_llm = env_bool("USE_LLM_CODER", default=False)
        self.llm = get_llm() if self.use_llm else None
        self.prompt = (
            ChatPromptTemplate.from_messages([("system", CODER_SYSTEM_PROMPT), ("human", CODER_HUMAN_PROMPT)])
            if self.use_llm
            else None
        )
        self.repair_prompt = (
            ChatPromptTemplate.from_messages(
                [("system", CODER_REPAIR_SYSTEM_PROMPT), ("human", CODER_REPAIR_HUMAN_PROMPT)]
            )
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

        # 优先让 LLM 根据完整 storyboard 直出脚本；失败则走模板兜底
        generated = self._generate_full_with_llm(scenes, project_title)
        if generated:
            return generated
        return template_code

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

    def _generate_full_with_llm(self, scenes: List[StoryboardScene], project_title: str) -> str:
        assert self.llm and self.prompt and self.repair_prompt and self.parser
        chain = self.prompt | self.llm | self.parser
        repair_chain = self.repair_prompt | self.llm | self.parser

        storyboard_json = "[\n" + ",\n".join(s.model_dump_json(indent=2) for s in scenes) + "\n]"
        required_ids = [s.scene_id for s in scenes]
        required_scene_classes = [f"Scene{i}" for i in required_ids]

        draft = chain.invoke({"project_title": project_title, "storyboard_json": storyboard_json})
        draft = _clean_code_block(draft)
        draft = _normalize_color_aliases(draft)

        if self._is_valid_generated_code(draft, required_ids):
            return draft

        repaired = repair_chain.invoke(
            {
                "required_scene_classes": ", ".join(required_scene_classes),
                "scene_ids": required_ids,
                "bad_code": draft,
            }
        )
        repaired = _clean_code_block(repaired)
        repaired = _normalize_color_aliases(repaired)
        if self._is_valid_generated_code(repaired, required_ids):
            return repaired
        return ""

    def _is_valid_generated_code(self, code: str, required_scene_ids: List[int]) -> bool:
        src = (code or "").strip()
        if not src:
            return False
        if "from manim import *" not in src:
            return False
        if "Tex(" in src or "MathTex(" in src:
            return False
        try:
            tree = ast.parse(src)
        except SyntaxError:
            return False

        class_defs = {n.name: n for n in tree.body if isinstance(n, ast.ClassDef)}
        for scene_id in required_scene_ids:
            class_name = f"Scene{scene_id}"
            cls = class_defs.get(class_name)
            if not cls:
                return False
            if not _has_construct_method(cls):
                return False
            if _has_create_on_list(cls):
                return False
        return True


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


def _clean_code_block(text: str) -> str:
    t = (text or "").strip()
    if not t.startswith("```"):
        return t
    lines = t.splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    return "\n".join(lines).strip()


def _has_construct_method(cls: ast.ClassDef) -> bool:
    for node in cls.body:
        if isinstance(node, ast.FunctionDef) and node.name == "construct":
            return True
    return False


def _has_create_on_list(cls: ast.ClassDef) -> bool:
    """
    检测 Scene.construct 中是否出现 Create(list_var)。
    这是 Manim 常见崩溃点（Create 仅适用于 VMobject）。
    """
    construct = None
    for node in cls.body:
        if isinstance(node, ast.FunctionDef) and node.name == "construct":
            construct = node
            break
    if not construct:
        return False

    list_like_vars: set[str] = set()
    for node in ast.walk(construct):
        if isinstance(node, ast.Assign):
            if isinstance(node.value, (ast.List, ast.ListComp)):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        list_like_vars.add(target.id)

    for node in ast.walk(construct):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "Create":
            if node.args and isinstance(node.args[0], ast.Name):
                if node.args[0].id in list_like_vars:
                    return True
    return False


def _normalize_color_aliases(code: str) -> str:
    """
    将 LLM 常见但 Manim 不存在的颜色别名，归一化为稳定可用的颜色常量。
    这里只做保守替换，避免改动过大。
    """
    if not code:
        return code
    replacements = {
        "DEEP_BLUE": "BLUE_E",
        "DARK_BLUE": "BLUE_D",
        "LIGHT_BLUE": "BLUE",
        "SKY_BLUE": "BLUE",
        "DARK_GRAY": "GRAY",
        "LIGHT_GRAY": "GRAY",
    }
    out = code
    for old, new in replacements.items():
        out = out.replace(old, new)
    return out

