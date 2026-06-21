import pytest

from evaluator import AnswerEvaluator

@pytest.fixture
def evaluator() -> AnswerEvaluator:
    return AnswerEvaluator(score_per_keyword=10)

def test_evaluate_matches_keywords(evaluator: Evaluator):
    score, max_score, matched = evaluator.evaluate("Inheritance allows subclass reuse", ["inheritance", "subclass", "reuse"])
    assert score == 30
    assert max_score == 30
    assert set(matched) == {"inheritance", "subclass", "reuse"}

def test_evaluate_partial_match(evaluator: Evaluator):
    score, max_score, matched = evaluator.evaluate("Use try except blocks", ["try", "except", "finally"])
    assert score == 20
    assert max_score == 30
    assert set(matched) == {"try", "except"}

def test_performance_category(evaluator: Evaluator):
    assert evaluator.performance_category(90) == "Excellent"
    assert evaluator.performance_category(75) == "Good"
    assert evaluator.performance_category(55) == "Average"
    assert evaluator.performance_category(45) == "Needs Improvement"
