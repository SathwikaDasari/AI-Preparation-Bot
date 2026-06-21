from dataclasses import dataclass
from typing import List

@dataclass
class ConceptItem:
    domain: str
    topic: str
    concept: str
    explanation: str
    beginner_explanation: str
    example: str
    interview_tip: str
    related_topics: List[str]
