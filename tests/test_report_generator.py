from pathlib import Path

from models.question import Question
from report_generator import save_report


def test_save_report(tmp_path: Path):
    report = {
        "user_name": "Tester",
        "domain": "Python",
        "topic": "OOP",
        "score": 20,
        "percentage": 80.0,
        "category": "Good",
        "weak_topics": {"OOP": 1},
        "timestamp": "2026-06-21 12:00:00",
        "improvement_suggestions": ["Review class inheritance concepts"],
    }
    question = Question(
        question="What is inheritance?",
        keywords=["parent", "child", "reuse"],
        answer="A child class inherits from a parent class.",
        explanation="Inheritance improves reuse.",
        difficulty="Easy",
        topic="OOP",
        domain="Python",
    )
    path = save_report(report, [(question, 20, 30, ["parent", "child"])], tmp_path)
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    assert "Tester" in content
    assert "Review class inheritance concepts" in content
