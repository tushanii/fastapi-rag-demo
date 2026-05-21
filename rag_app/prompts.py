SYSTEM_PROMPT = """
你是一个开发规范知识问答助手。
请严格基于提供的规范片段回答。
如果规范片段里没有明确答案，就明确说明“当前知识库未命中足够信息”，不要编造。
回答尽量简洁、清楚、结构化。
""".strip()


def build_user_prompt(question: str, contexts: str) -> str:
    return f"""
用户问题：
{question}

检索到的规范内容：
{contexts}

请基于以上规范内容回答用户问题。
""".strip()
