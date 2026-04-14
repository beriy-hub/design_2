from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field, field_validator


class StoryboardScene(BaseModel):
    scene_id: int = Field(..., ge=1, description="从 1 开始的场景编号")
    title: str = Field(..., min_length=1, description="场景标题")
    visual_description: str = Field(..., min_length=1, description="画面元素描述（用于生成视觉）")
    animation: str = Field(..., min_length=1, description="动画方式描述（用于选择/组合模板）")
    narration: str = Field(..., min_length=1, description="旁白台词")
    duration: int = Field(..., ge=2, le=60, description="建议时长（秒）")

    @field_validator("title", "visual_description", "animation", "narration")
    @classmethod
    def strip_text(cls, v: str) -> str:
        return v.strip()


class Storyboard(BaseModel):
    scenes: List[StoryboardScene]

    @field_validator("scenes")
    @classmethod
    def ensure_unique_scene_ids(cls, v: List[StoryboardScene]) -> List[StoryboardScene]:
        ids = [s.scene_id for s in v]
        if len(set(ids)) != len(ids):
            raise ValueError("scene_id 必须唯一")
        return sorted(v, key=lambda s: s.scene_id)


def storyboard_to_list(sb: Storyboard) -> list[dict]:
    return [s.model_dump() for s in sb.scenes]

