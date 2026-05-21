from typing import List

from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


class KnowledgeItem(BaseModel):
    id: str
    title: str
    category: str
    keywords: List[str]
    content: str


class ChatResponse(BaseModel):
    question: str
    matches: List[KnowledgeItem]
    answer: str
