import json
from pathlib import Path

from knowledge_base import KnowledgeBase


def test_load_knowledge_base(tmp_path: Path):
    sample = tmp_path / "python.json"
    sample.write_text(json.dumps([
        {
            "topic": "OOP",
            "concept": "Polymorphism",
            "explanation": "Polymorphism allows the same action to behave differently.",
            "beginner_explanation": "It means many forms for the same method.",
            "example": "A button click can trigger different actions depending on the screen.",
            "interview_tip": "Mention runtime behavior and method overriding.",
            "related_topics": ["Inheritance", "Abstraction"],
        }
    ]), encoding="utf-8")
    kb = KnowledgeBase(tmp_path)
    assert kb.get_domains() == ["Python"]
    concept = kb.search_concept("What is polymorphism?", "Python")
    assert concept is not None
    assert concept.concept == "Polymorphism"
    assert "many forms" in concept.beginner_explanation.lower()
