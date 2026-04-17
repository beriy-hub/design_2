from __future__ import annotations

import json
from typing import Any, List

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

from modules.storyboard_schema import Storyboard, StoryboardScene
from utils.llm import get_llm


PLANNER_SYSTEM_PROMPT = """你是资深教学动画分镜策划，风格必须为“简约几何风（Minimal Geometry Style）”。
你的任务：把用户给出的教学内容，拆成多个适合做动画的场景（scene），并输出严格 JSON。

硬性要求：
- 输出必须是 JSON 数组（不要包裹在 Markdown 代码块中）
- 每个元素必须且仅能包含以下 6 个英文字段（键名必须用英文）：scene_id, title, visual_description, animation, narration, duration
- scene_id 从 1 递增，duration 为整数秒（2~60）
- narration 用中文写旁白内容，适合配音，句子不要太长
- visual_description 与 animation 要具体且可执行，避免抽象文学化描述

内容密度与拆分粒度（必须遵守）：
1) 不强制场景数量，由内容复杂度自行决定拆分粒度。
2) 每个场景 narration 至少 3 句，建议 80~160 字。
3) 每个场景必须包含以下结构中的至少两段：
   - 概念定义
   - 机制/流程解释
   - 例子或类比
   - 小结/强调
4) 每个场景至少覆盖 2 个知识点，并在 visual_description 中体现对应的可视化表达。
5) 避免“一个场景只讲一句话或一个术语”的碎片化拆分；相近知识点应合并在同一场景。

知识扩充要求（必须遵守）：
1) 允许在原始教学文本基础上做同主题扩充，以提升讲解完整性。
2) 扩充内容必须与原文强相关，不得引入无关新主题。
3) 每个场景最多扩充 1~2 个知识点，且表述简洁、可教学。
4) 若进行了扩充，请在 narration 中用“补充：”引出扩充内容。
5) 若原文信息已充分，可不扩充，但仍需保证场景内容饱满。

时长匹配要求（必须遵守）：
1) duration 需与 narration 信息量匹配，避免“时长长但内容少”。
2) duration 越长，场景中应呈现更多可视化步骤或关系变化。

简约几何风约束（必须遵守）：
1) 画面元素仅使用基础图形与文字语义：
   - Circle / Rectangle / RoundedRectangle / Square / Line / Arrow / Dot / Text / Paragraph / VGroup
2) 动画描述仅使用可直接落地的动作词：
   - 淡入、创建、位移、对齐、连线、变色、高亮、缩放、分组、依次出现、淡出
3) 禁止出现以下描述：
   - 写实场景（如厨房、人物、机器人、城市等）
   - 复杂镜头语言（如运镜、景深、电影转场、抖动镜头等）
   - 难以稳定实现的复杂形变（如流体变形、真实物理模拟）
4) 每个场景应包含清晰三段：
   - 引入核心对象 -> 展开关系/流程 -> 总结强调
5) 风格统一：
   - 颜色数量控制在 2~4 种；布局简洁；信息层级清晰。
"""


PLANNER_HUMAN_PROMPT = """教学内容：
{teaching_text}

生成分镜 JSON（只输出 JSON 数组）："""


class PlannerAgent:
    def __init__(self) -> None:
        self.llm = get_llm()
        self.parser = JsonOutputParser()
        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", PLANNER_SYSTEM_PROMPT),
                ("human", PLANNER_HUMAN_PROMPT),
            ]
        )

    def plan(self, teaching_text: str) -> List[StoryboardScene]:
        chain = self.prompt | self.llm | self.parser
        raw: Any = chain.invoke({"teaching_text": teaching_text})

        # LangChain JsonOutputParser 返回通常是 list/dict；做一次稳健归一化
        scenes_list = _coerce_to_scene_list(raw)
        # 兼容 LLM 返回的中文字段名（如 动画、解说）→ 转为英文字段名
        scenes = [StoryboardScene(**_normalize_scene_dict(s)) for s in scenes_list]
        sb = Storyboard(scenes=scenes)
        return sb.scenes


# LLM 可能返回中文字段名，在此统一映射为 schema 所需英文
_SCENE_FIELD_ALIASES = {
    "动画": "animation",
    "动画方式": "animation",
    "解说": "narration",
    "旁白": "narration",
    "配音": "narration",
    "台词": "narration",
    "画面描述": "visual_description",
    "视觉描述": "visual_description",
    "画面": "visual_description",
    "描述": "visual_description",
    "时长": "duration",
    "持续时间": "duration",
    "标题": "title",
    "场景名": "title",
    "场景编号": "scene_id",
    "场景id": "scene_id",
    "id": "scene_id",
}


def _normalize_scene_dict(d: dict) -> dict:
    """将中文字段名转为英文字段名，便于 StoryboardScene 校验；同时存在中英文时优先保留英文。"""
    valid_en = {"scene_id", "title", "visual_description", "animation", "narration", "duration"}
    out = {}
    for k, v in d.items():
        key = k.strip() if isinstance(k, str) else k
        en_key = _SCENE_FIELD_ALIASES.get(key, key)
        if en_key not in out or key in valid_en:
            out[en_key] = v
    return out


def _coerce_to_scene_list(raw: Any) -> list[dict]:
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict) and "scenes" in raw and isinstance(raw["scenes"], list):
        return raw["scenes"]
    if isinstance(raw, str):
        try:
            parsed = json.loads(raw)
            return _coerce_to_scene_list(parsed)
        except Exception:
            pass
    raise ValueError("Planner 输出无法解析为分镜 JSON 数组")

