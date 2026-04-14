from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class TemplateChoice:
    name: str
    rationale: str


def choose_template(visual_description: str, animation_description: str) -> TemplateChoice:
    """
    轻量模板选择器：根据描述关键词选择最合适的 Manim 画面/动画模板。
    这是一个可扩展点：后续可以替换为更复杂的分类器或 LLM 路由。
    """
    v = (visual_description or "").lower()
    a = (animation_description or "").lower()

    if any(k in v for k in ["cpu", "进程", "process", "线程", "thread", "block", "blocks", "方块", "盒子", "box"]):
        return TemplateChoice(
            name="boxes",
            rationale="包含 CPU/进程/线程/方块等关键词，使用方块序列与标签更贴合",
        )
    if any(k in v for k in ["graph", "图", "曲线", "函数", "function", "plot"]):
        return TemplateChoice(name="graph_axes", rationale="包含函数/图表关键词，使用坐标轴与曲线更贴合")
    if any(k in v for k in ["table", "表格", "对比", "compare", "comparison"]):
        return TemplateChoice(name="comparison", rationale="包含对比/表格关键词，使用左右对照布局")
    if "appear" in a or "出现" in a or "逐个" in a or "sequential" in a:
        return TemplateChoice(name="title_and_bullets", rationale="强调逐步出现，适合标题+要点逐条呈现")
    return TemplateChoice(name="title_and_caption", rationale="默认模板：标题+说明文字")


def manim_file_header() -> str:
    return (
        "from __future__ import annotations\n"
        "\n"
        "from manim import *\n"
        "\n"
        "config.frame_rate = 30\n"
        "\n"
    )


def template_title_and_caption(title: str, caption: str) -> str:
    # 用 join 避免三引号字符串带入源码缩进
    return "\n".join([
        f"title_mob = Text({title!r}).scale(0.9).to_edge(UP)",
        f"caption_mob = Paragraph({caption!r}, alignment=\"center\").scale(0.55).next_to(title_mob, DOWN, buff=0.6)",
        "self.play(Write(title_mob))",
        "self.play(FadeIn(caption_mob, shift=DOWN))",
        "self.wait(1)",
    ])


def template_title_and_bullets(title: str, bullets: Iterable[str]) -> str:
    bullets_list = [b.strip() for b in bullets if b.strip()]
    if not bullets_list:
        bullets_list = ["关键点 1", "关键点 2", "关键点 3"]
    bullets_list_literal = "[" + ", ".join(repr(b) for b in bullets_list[:6]) + "]"
    return "\n".join([
        f"title_mob = Text({title!r}).scale(0.9).to_edge(UP)",
        "self.play(Write(title_mob))",
        f"items = VGroup(*[Text(t).scale(0.6) for t in {bullets_list_literal}])",
        "items.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(title_mob, DOWN, buff=0.6).to_edge(LEFT)",
        "for it in items:",
        "    self.play(FadeIn(it, shift=RIGHT), run_time=0.4)",
        "self.wait(1)",
    ])


def template_boxes_cpu_processes(title: str, narration: str) -> str:
    return "\n".join([
        f"title_mob = Text({title!r}).scale(0.9).to_edge(UP)",
        "self.play(Write(title_mob))",
        "",
        "cpu = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.2).set_stroke(WHITE, 2)",
        'cpu_label = Text("CPU").scale(0.6).move_to(cpu)',
        "cpu_group = VGroup(cpu, cpu_label).to_edge(LEFT).shift(DOWN * 0.2)",
        "",
        "proc_boxes = VGroup(*[",
        "    RoundedRectangle(corner_radius=0.15, width=3.0, height=0.8).set_stroke(BLUE_C, 2)",
        "    for _ in range(3)",
        "])",
        'proc_labels = VGroup(*[Text(f"Process {i+1}").scale(0.45) for i in range(3)])',
        "for b, t in zip(proc_boxes, proc_labels):",
        "    t.move_to(b)",
        "procs = VGroup(*[VGroup(b, t) for b, t in zip(proc_boxes, proc_labels)])",
        "procs.arrange(DOWN, buff=0.35).to_edge(RIGHT).shift(DOWN * 0.2)",
        "",
        "arrow = Arrow(cpu_group.get_right(), procs.get_left(), buff=0.2)",
        "self.play(FadeIn(cpu_group, shift=RIGHT))",
        "for p in procs:",
        "    self.play(FadeIn(p, shift=LEFT), run_time=0.35)",
        "self.play(GrowArrow(arrow), run_time=0.5)",
        "",
        f"caption_mob = Paragraph({narration!r}, alignment=\"center\").scale(0.5).to_edge(DOWN)",
        "self.play(FadeIn(caption_mob, shift=UP))",
        "self.wait(1)",
    ])


def template_comparison(title: str, left: str, right: str, left_title: str = "A", right_title: str = "B") -> str:
    return "\n".join([
        f"title_mob = Text({title!r}).scale(0.9).to_edge(UP)",
        "self.play(Write(title_mob))",
        "",
        "left_box = RoundedRectangle(corner_radius=0.2, width=5.2, height=2.8).set_stroke(GREEN_C, 2)",
        "right_box = RoundedRectangle(corner_radius=0.2, width=5.2, height=2.8).set_stroke(RED_C, 2)",
        "left_box.to_edge(LEFT).shift(DOWN * 0.2)",
        "right_box.to_edge(RIGHT).shift(DOWN * 0.2)",
        "",
        f"left_head = Text({left_title!r}).scale(0.6).next_to(left_box, UP, buff=0.2)",
        f"right_head = Text({right_title!r}).scale(0.6).next_to(right_box, UP, buff=0.2)",
        "",
        f"left_text = Paragraph({left!r}, alignment=\"left\").scale(0.45).move_to(left_box)",
        f"right_text = Paragraph({right!r}, alignment=\"left\").scale(0.45).move_to(right_box)",
        "",
        "self.play(FadeIn(left_box), FadeIn(right_box))",
        "self.play(Write(left_head), Write(right_head))",
        "self.play(FadeIn(left_text, shift=UP), FadeIn(right_text, shift=UP))",
        "self.wait(1)",
    ])


def template_graph_axes(title: str, caption: str) -> str:
    return "\n".join([
        f"title_mob = Text({title!r}).scale(0.9).to_edge(UP)",
        "self.play(Write(title_mob))",
        "axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8, y_length=4, tips=False)",
        "axes.next_to(title_mob, DOWN, buff=0.6)",
        "curve = axes.plot(lambda x: 0.1 * (x ** 2), color=YELLOW)",
        "self.play(Create(axes))",
        "self.play(Create(curve))",
        f"caption_mob = Paragraph({caption!r}, alignment=\"center\").scale(0.5).to_edge(DOWN)",
        "self.play(FadeIn(caption_mob, shift=UP))",
        "self.wait(1)",
    ])

