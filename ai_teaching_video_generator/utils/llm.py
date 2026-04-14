from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 项目根目录（utils 的上一级），便于从 D:\A 运行时仍能加载项目内 .env
_PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class LLMConfig:
    model: str
    temperature: float = 0.2


def get_llm(config: Optional[LLMConfig] = None) -> ChatOpenAI:
    """
    统一创建 LangChain ChatOpenAI 客户端。

    支持两类后端：
    - OpenAI（默认）：使用 OPENAI_API_KEY / OPENAI_MODEL
    - 千问（DashScope OpenAI 兼容模式）：使用 DASHSCOPE_API_KEY / OPENAI_MODEL + OPENAI_BASE_URL

    相关环境变量：
    - LLM_PROVIDER: "openai" | "qwen"（默认 openai）
    - OPENAI_API_KEY: OpenAI Key（或在 qwen 模式下也可复用）
    - DASHSCOPE_API_KEY / QWEN_API_KEY: 千问 Key（推荐用 DASHSCOPE_API_KEY）
    - OPENAI_MODEL: 模型名（openai: gpt-4o-mini 等；qwen: qwen-plus/qwen-max 等）
    - OPENAI_BASE_URL: OpenAI 兼容接口地址（qwen 默认 https://dashscope.aliyuncs.com/compatible-mode/v1）
    """
    load_dotenv(_PROJECT_ROOT / ".env", override=False)
    provider = (os.getenv("LLM_PROVIDER") or "openai").strip().lower()

    temperature = config.temperature if config else float(os.getenv("OPENAI_TEMPERATURE", "0.2"))

    if provider in {"qwen", "dashscope"}:
        base_url = (os.getenv("OPENAI_BASE_URL") or "https://dashscope.aliyuncs.com/compatible-mode/v1").strip()
        api_key = (
            os.getenv("DASHSCOPE_API_KEY")
            or os.getenv("QWEN_API_KEY")
            or os.getenv("OPENAI_API_KEY")
            or ""
        ).strip()
        if not api_key:
            raise ValueError("缺少千问 API Key：请设置 DASHSCOPE_API_KEY（推荐）或 QWEN_API_KEY。")

        model = (config.model if config else None) or os.getenv("OPENAI_MODEL") or "qwen-plus"
        return ChatOpenAI(model=model, temperature=temperature, api_key=api_key, base_url=base_url)

    # default: openai
    api_key = (os.getenv("OPENAI_API_KEY") or "").strip()
    if not api_key:
        raise ValueError("缺少 OpenAI API Key：请设置 OPENAI_API_KEY。")
    model = (config.model if config else None) or os.getenv("OPENAI_MODEL") or "gpt-4o-mini"
    base_url = (os.getenv("OPENAI_BASE_URL") or "").strip() or None
    if base_url:
        return ChatOpenAI(model=model, temperature=temperature, api_key=api_key, base_url=base_url)
    return ChatOpenAI(model=model, temperature=temperature, api_key=api_key)

