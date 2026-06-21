import difflib
import logging
import re
from typing import List, Optional, Tuple

import numpy as np
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class AnswerEvaluator:
    """Evaluates user answers with keyword matching and semantic similarity."""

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
        self.model_available = self.model is not None

    def _load_model(self) -> Optional[SentenceTransformer]:
        try:
            return SentenceTransformer(self.MODEL_NAME)
        except Exception:
            logger.debug(
                "Could not download the semantic model online. Trying local cache only.")
        try:
            return SentenceTransformer(self.MODEL_NAME, local_files_only=True)
        except Exception:
            logger.debug(
                "Semantic similarity model unavailable. Falling back to lightweight similarity heuristics.")
            return None

    def evaluate(
        self,
        user_answer: str,
        expected_answer: str,
        expected_keywords: List[str],
    ) -> dict:
        normalized_answer = user_answer.strip()
        normalized_expected = expected_answer.strip()

        keyword_score_pct, matched_keywords, missing_keywords = self._keyword_score(
            normalized_answer,
            expected_keywords,
        )
        similarity_pct = self._semantic_similarity(normalized_answer, normalized_expected)
        final_score = self._combine_scores(keyword_score_pct, similarity_pct)
        feedback = self._generate_feedback(
            final_score,
            matched_keywords,
            missing_keywords,
            similarity_pct,
        )

        return {
            "final_score": final_score,
            "matched_keywords": matched_keywords,
            "missing_keywords": missing_keywords,
            "feedback": feedback,
        }

    def _keyword_score(
        self,
        user_answer: str,
        expected_keywords: List[str],
    ) -> Tuple[float, List[str], List[str]]:
        normalized_answer = user_answer.lower()
        answer_tokens = re.findall(r"\w+", normalized_answer)
        matched_keywords = []

        for keyword in expected_keywords:
            lowered_keyword = keyword.lower()
            if lowered_keyword in normalized_answer:
                matched_keywords.append(keyword)
                continue
            keyword_tokens = re.findall(r"\w+", lowered_keyword)
            for token in keyword_tokens:
                if self._close_match(token, answer_tokens):
                    matched_keywords.append(keyword)
                    break

        matched_keywords = sorted(set(matched_keywords), key=lambda x: expected_keywords.index(x))
        missing_keywords = [k for k in expected_keywords if k not in matched_keywords]
        keyword_total = len(expected_keywords) * self.score_per_keyword
        keyword_score = len(matched_keywords) * self.score_per_keyword
        keyword_score_pct = round((keyword_score / keyword_total) * 100, 2) if keyword_total else 0.0
        logger.debug(
            "Keyword score: %s%%, matched: %s, missing: %s",
            keyword_score_pct,
            matched_keywords,
            missing_keywords,
        )
        return keyword_score_pct, matched_keywords, missing_keywords

    def _semantic_similarity(self, user_answer: str, expected_answer: str) -> float:
        if not user_answer or not expected_answer:
            return 0.0
        if self.model_available:
            try:
                embeddings = self.model.encode([user_answer, expected_answer])
                similarity = self._cosine_similarity(embeddings[0], embeddings[1])
                similarity_pct = round(similarity * 100, 2)
                logger.debug("Semantic similarity: %s%%", similarity_pct)
                return similarity_pct
            except Exception:
                logger.exception("Semantic similarity computation failed")
                self.model_available = False
        return self._semantic_similarity_fallback(user_answer, expected_answer)

    def _semantic_similarity_fallback(self, user_answer: str, expected_answer: str) -> float:
        answer_tokens = set(re.findall(r"\w+", user_answer.lower()))
        expected_tokens = set(re.findall(r"\w+", expected_answer.lower()))
        if not answer_tokens or not expected_tokens:
            return 0.0

        intersection = answer_tokens.intersection(expected_tokens)
        union = answer_tokens.union(expected_tokens)
        jaccard = len(intersection) / len(union)
        sequence_ratio = difflib.SequenceMatcher(
            None, user_answer.lower(), expected_answer.lower()
        ).ratio()
        similarity_pct = round((jaccard * 0.6 + sequence_ratio * 0.4) * 100, 2)
        logger.debug("Fallback semantic similarity: %s%%", similarity_pct)
        return similarity_pct

    def _combine_scores(self, keyword_pct: float, similarity_pct: float) -> int:
        combined_pct = (keyword_pct * self.keyword_weight) + (similarity_pct * self.semantic_weight)
        if not self.model_available:
            combined_pct = keyword_pct * 1.0
        final_score = max(0, min(100, int(round(combined_pct))))
        logger.debug(
            "Combined score: keyword=%s%% similarity=%s%% final=%s",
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
            core_idea = matched_keywords[0] if matched_keywords else "the concept"
            feedback = (
                f"Good answer. You captured the main idea of {core_idea}. Interviewers would expect this explanation."
            )
        elif score >= 75:
            if missing_keywords:
                examples = ", ".join(missing_keywords[:2])
                feedback = (
                    f"Nice start. You understand the concept, but you could strengthen your answer by mentioning {examples}."
                )
            else:
                feedback = (
                    "Nice start. Your answer is on the right track, and adding a little more detail will make it stronger for interviews."
                )
        else:
            if missing_keywords:
                examples = ", ".join(missing_keywords[:3])
                feedback = (
                    "You are heading in the right direction, but your answer misses some important concepts. "
                    f"Review the explanation below and consider including {examples}."
                )
            else:
                feedback = (
                    "You are heading in the right direction, but your answer misses some important concepts. "
                    "Review the explanation below and try again later."
                )

        return feedback

    def performance_category(self, percentage: float) -> str:
        if percentage >= 90:
            return "Excellent"
        if percentage >= 75:
            return "Good foundation"
        if percentage >= 50:
            return "Developing understanding"
        return "Needs more practice"

    @staticmethod
    def _close_match(token: str, words: List[str]) -> bool:
        match = difflib.get_close_matches(token, words, n=1, cutoff=0.8)
        return len(match) > 0

    @staticmethod
    def _cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
        dot_product = np.dot(vec_a, vec_b)
        norm_a = np.linalg.norm(vec_a)
        norm_b = np.linalg.norm(vec_b)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(dot_product / (norm_a * norm_b))


# Backwards compatibility alias
AnswerEvaluatorAlias = AnswerEvaluator
