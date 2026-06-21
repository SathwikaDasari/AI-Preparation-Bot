from pathlib import Path

from assistant import LearningAssistant
from knowledge_base import KnowledgeBase


def test_assistant_responds_to_concept(tmp_path: Path):
    sample = tmp_path / "java.json"
    sample.write_text(
        "[\n"
        "  {\n"
        "    \"topic\": \"OOP\",\n"
        "    \"concept\": \"Polymorphism\",\n"
        "    \"explanation\": \"Polymorphism means many forms.\",\n"
        "    \"beginner_explanation\": \"The same method name can do different things.\",\n"
        "    \"example\": \"A remote control works with many devices.\",\n"
        "    \"interview_tip\": \"Highlight runtime method selection.\",\n"
        "    \"related_topics\": [\"Inheritance\"]\n"
        "  }\n"
        "]",
        encoding="utf-8",
    )
    kb = KnowledgeBase(tmp_path)
    assistant = LearningAssistant(kb)
    response = assistant.respond("What is polymorphism in Java?")
    assert "Polymorphism" in response["response"]
    assert "runtime" in response["response"].lower()


def test_assistant_generates_roadmap(tmp_path: Path):
    sample = tmp_path / "python.json"
    sample.write_text(
        "[]",
        encoding="utf-8",
    )
    kb = KnowledgeBase(tmp_path)
    assistant = LearningAssistant(kb)
    roadmap = assistant.generate_roadmap("I want to learn Python")
    assert "Step 1" in roadmap
    assert "Python" in roadmap or "roadmap" in roadmap
