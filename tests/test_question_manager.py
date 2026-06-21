import json
from pathlib import Path

import pytest

from question_manager import QuestionManager

@pytest.fixture
def data_dir(tmp_path: Path):
    sample = tmp_path / "python.json"
    sample.write_text(json.dumps([
        {
            "question": "What is inheritance?",
            "keywords": ["parent", "child", "reuse"],
            "answer": "Inheritance allows a child class to inherit properties and methods from a parent class.",
            "explanation": "Inheritance promotes code reuse and establishes an IS-A relationship.",
            "difficulty": "Easy",
            "topic": "OOP"
        }
    ]), encoding="utf-8")
    return tmp_path

@pytest.fixture
def manager(data_dir: Path):
    manager = QuestionManager(data_dir)
    manager.load_questions()
    return manager

def test_load_questions(manager: QuestionManager):
    domains = manager.get_domains()
    assert domains == ["Python"]
    assert len(manager.get_questions("Python")) == 1

def test_get_topics(manager: QuestionManager):
    assert manager.get_topics("Python") == ["OOP"]
