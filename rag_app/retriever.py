from typing import Dict, List

from .vectorstore import VectorStore


class Retriever:
    def __init__(self, knowledge: List[Dict]):
        self.store = VectorStore(knowledge)

    def get_matches(self, question: str, top_k: int = 3) -> List[Dict]:
        results = self.store.search(question, top_k=top_k)
        matches = []
        for score, item in results:
            matches.append(
                {
                    "id": item["id"],
                    "title": item["title"],
                    "category": item["category"],
                    "keywords": item["keywords"],
                    "content": item["content"],
                    "score": round(score, 4),
                }
            )
        return matches
