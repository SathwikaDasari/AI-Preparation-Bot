from dataclasses import dataclass
from typing import List

@dataclass
class Question:
    question: str
    keywords: List[str]
    answer: str
    explanation: str
    difficulty: str
    topic: str
    domain: str
