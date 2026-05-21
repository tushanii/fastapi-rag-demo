from typing import Dict, List

import httpx

from .config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL
from .prompts import SYSTEM_PROMPT, build_user_prompt


def build_context(matches: List[Dict]) -> str:
    if not matches:
        return "未命中相关规范内容。"

    parts = []
    for idx, item in enumerate(matches, start=1):
        parts.append(
            f"{idx}. 标题：{item['title']}\n"
            f"   分类：{item['category']}\n"
            f"   内容：{item['content']}"
        )
    return "\n\n".join(parts)


def build_local_answer(question: str, matches: List[Dict]) -> str:
    if not matches:
        return f"当前知识库未命中足够信息，暂时无法直接回答：{question}"

    lines = [f"针对问题：{question}", "", "命中的规范内容："]
    for idx, item in enumerate(matches, start=1):
        lines.append(f"{idx}. {item['title']}（{item['category']}）")
        lines.append(f"   {item['content']}")
    lines.append("")
    lines.append("这是一个简化版的本地生成结果。")
    return "\n".join(lines)


async def ask_model(question: str, matches: List[Dict]) -> str:
    if not DEEPSEEK_API_KEY:
        return build_local_answer(question, matches)

    context = build_context(matches)
    payload = {
        "model": DEEPSEEK_MODEL,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(question, context)},
        ],
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            f"{DEEPSEEK_BASE_URL}/chat/completions",
            headers={
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json",
            },
            json=payload,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
