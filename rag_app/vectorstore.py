from typing import Dict, List, Tuple

from langchain_community.vectorstores import FAISS

from .embeddings import get_embedding_model


class VectorStore:
    def __init__(self, knowledge: List[Dict]):
        self.embedding_model = get_embedding_model()
        self.items = []
        self.texts = []

        for item in knowledge:
            text = " ".join(
                [
                    item["title"],
                    item["category"],
                    " ".join(item["keywords"]),
                    item["content"],
                ]
            )
            self.items.append({**item, "_source_text": text})
            self.texts.append(text)

        self.store = FAISS.from_texts(
            texts=self.texts,
            embedding=self.embedding_model,
            metadatas=[
                {
                    "id": item["id"],
                    "title": item["title"],
                    "category": item["category"],
                    "keywords": item["keywords"],
                    "content": item["content"],
                }
                for item in self.items
            ],
        )

    def search(self, question: str, top_k: int = 3) -> List[Tuple[float, Dict]]:
        docs_scores = self.store.similarity_search_with_score(question, k=top_k)
        results = []
        for doc, score in docs_scores:
            meta = doc.metadata
            results.append(
                (
                    float(score),
                    {
                        "id": meta["id"],
                        "title": meta["title"],
                        "category": meta["category"],
                        "keywords": meta["keywords"],
                        "content": meta["content"],
                    },
                )
            )
        return results
