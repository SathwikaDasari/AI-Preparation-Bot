import logging
from typing import List, Tuple

import numpy as np
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class AnswerEvaluator:
    """Evaluates answers using keyword matching and semantic similarity."""

    MODEL_NAME = "all-MiniLM-L6-v2"

    def __init__(
        self,
        keyword_weight: float = 0.4,
        semantic_weight: float = 0.6,
        score_per_keyword: int = 10,
    ):
        self.keyword_weight = keyword_weight
        self.semantic_weight = semantic_weight
        self.score_per_keyword = score_per_keyword
        self.model = self._load_model()

    def _load_model(self) -> SentenceTransformer:
        try:
            return SentenceTransformer(self.MODEL_NAME)
        except Exception as exc:
            logger.exception("Failed to load semantic similarity model")
            raise RuntimeError(
                "Could not load sentence-transformers model. "
                "Ensure internet access and correct library installation."
            ) from exc

    def evaluate(
        self,
        user_answer: str,
        expected_answer: str,
        expected_keywords: List[str],
    ) -> dict:
        user_text = user_answer.strip()
        expected_text = expected_answer.strip()
        keyword_score, matched_keywords, missing_keywords = self._keyword_score(
            user_text, expected_keywords
        )
        similarity_pct = self._semantic_similarity(user_text, expected_text)
        final_score = self._combine_scores(keyword_score, similarity_pct)
        feedback = self._generate_feedback(
            final_score, matched_keywords, missing_keywords, similarity_pct
        )
        return {
            "score": final_score,
            "matched_keywords": matched_keywords,
            "missing_keywords": missing_keywords,
            "similarity_percentage": similarity_pct,
            "feedback": feedback,
        }

    def _keyword_score(
        self, user_answer: str, expected_keywords: List[str]
    ) -> Tuple[float, List[str], List[str]]:
        normalized_answer = user_answer.lower()
        matched_keywords = [
            keyword for keyword in expected_keywords if keyword.lower() in normalized_answer
        ]
        missing_keywords = [
            keyword for keyword in expected_keywords if keyword.lower() not in normalized_answer
        ]
        keyword_total = len(expected_keywords) * self.score_per_keyword
        keyword_score = len(matched_keywords) * self.score_per_keyword
        keyword_score_pct = 0.0
        if keyword_total > 0:
            keyword_score_pct = round((keyword_score / keyword_total) * 100, 2)
        logger.debug(
            "Keyword score: %s, matched: %s, missing: %s",
            keyword_score_pct,
            matched_keywords,
            missing_keywords,
        )
        return keyword_score_pct, matched_keywords, missing_keywords

    def _semantic_similarity(self, user_answer: str, expected_answer: str) -> float:
        if not user_answer or not expected_answer:
            return 0.0
        try:
            embeddings = self.model.encode([user_answer, expected_answer])
            similarity = self._cosine_similarity(embeddings[0], embeddings[1])
            similarity_pct = round(similarity * 100, 2)
            logger.debug("Semantic similarity: %s", similarity_pct)
            return similarity_pct
        except Exception as exc:
            logger.exception("Semantic similarity computation failed")
            return 0.0

    def _combine_scores(self, keyword_pct: float, similarity_pct: float) -> int:
        final_pct = (keyword_pct * self.keyword_weight) + (similarity_pct * self.semantic_weight)
        final_score = round(final_pct / 2) * 2
        final_score = max(0, min(100, int(final_score)))
        logger.debug(
            "Combined score: keyword=%s similarity=%s final=%s",
            keyword_pct,
            similarity_pct,
            final_score,
        )
        return final_score

    def _generate_feedback(
        self,
        score: int,
        matched_keywords: List[str],
        missing_keywords: List[str],
        similarity_pct: float,
    ) -> str:
        if score >= 90:
            category = "Excellent"
        elif score >= 75:
            category = "Good"
        elif score >= 50:
            category = "Average"
        else:
            category = "Needs Improvement"

        clues = []
        if missing_keywords:
            clues.append(
                "Try to incorporate terms: " + ", ".join(missing_keywords)
            )
        if similarity_pct >= 85:
            clues.append("Your answer captures the concept well.")
        elif similarity_pct >= 60:
            clues.append("The answer is on the right track but can be clarified further.")
        else:
            clues.append("Consider revising the answer to align more closely with the expected concept.")

        return (
            f"Category: {category}. "
            f"Keyword match: {len(matched_keywords)} matched, {len(missing_keywords)} missing. "
            f"Similarity: {similarity_pct}%. "
            + " ".join(clues)
        )

    @staticmethod
    def _cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
        dot = np.dot(vec_a, vec_b)
        norm_a = np.linalg.norm(vec_a)
        norm_b = np.linalg.norm(vec_b)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(dot / (norm_a * norm_b))
