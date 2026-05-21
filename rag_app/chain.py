from typing import Dict

from langchain_core.runnables import RunnableLambda

from .llm import ask_model
from .retriever import Retriever


class RagChain:
    def __init__(self, retriever: Retriever):
        self.retriever = retriever

    async def run(self, question: str) -> Dict:
        matches = self.retriever.get_matches(question)
        answer = await ask_model(question, matches)
        return {
            "question": question,
            "matches": matches,
            "answer": answer,
        }


def build_langchain_style_chain(retriever: Retriever):
    async def _run(question: str):
        matches = retriever.get_matches(question)
        answer = await ask_model(question, matches)
        return {
            "question": question,
            "matches": matches,
            "answer": answer,
        }

    return RunnableLambda(_run)
