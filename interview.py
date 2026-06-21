import random
import time
from datetime import datetime
from typing import List, Tuple

from evaluator import AnswerEvaluator
from models.question import Question
from question_manager import QuestionManager

class InterviewSession:
    def __init__(
        self,
        question_manager: QuestionManager,
        evaluator: AnswerEvaluator,
        user_name: str,
        mode: str,
        domain: str = None,
        topic: str = None,
        time_per_question: int = 90,
        question_count: int = 5,
    ):
        self.question_manager = question_manager
        self.evaluator = evaluator
        self.user_name = user_name
        self.mode = mode
        self.domain = domain
        self.topic = topic
        self.time_per_question = time_per_question
        self.question_count = question_count
        self.history: List[Tuple[Question, int, int, List[str]]] = []

    def run(self) -> dict:
        questions = self._select_questions()
        total_score = 0
        total_max_score = 0
        weak_topics = {}
        strong_topics = {}

        for index, question in enumerate(questions, start=1):
            print(f"\nQuestion {index}/{len(questions)}")
            print(f"Topic: {question.topic} | Difficulty: {question.difficulty}")
            print(question.question)
            print("Type your answer and press Enter.\n")
            start_time = time.time()
            user_answer = input("Your answer: ").strip()
            elapsed_time = time.time() - start_time
            if elapsed_time > self.time_per_question:
                print("Time is up for this question. Answer recorded as-is.")
            evaluation = self.evaluator.evaluate(user_answer, question.answer, question.keywords)
            score = evaluation["final_score"]
            total_score += score
            total_max_score += 100
            if score < 100:
                weak_topics[question.topic] = weak_topics.get(question.topic, 0) + 1
            else:
                strong_topics[question.topic] = strong_topics.get(question.topic, 0) + 1
            self.history.append((question, score, 100, evaluation["matched_keywords"]))
            self._display_feedback(question, evaluation)

        percentage = self._calculate_percentage(total_score, total_max_score)
        category = self.evaluator.performance_category(percentage)
        improvement_suggestions = self._build_improvement_suggestions(percentage, weak_topics)
        report = {
            "user_name": self.user_name,
            "domain": self.domain or "All",
            "topic": self.topic or "Mixed",
            "score": total_score,
            "percentage": percentage,
            "category": category,
            "strong_areas": sorted(strong_topics.items(), key=lambda item: item[1], reverse=True),
            "weak_topics": weak_topics,
            "improvement_suggestions": improvement_suggestions,
            "coach_feedback": self._build_coach_feedback(category, weak_topics),
            "timestamp": datetime.now().isoformat(sep=" ", timespec="seconds"),
        }
        self._display_summary(report)
        return report

    def _select_questions(self) -> List[Question]:
        if self.mode == "Mock Interview":
            return self.question_manager.get_random_questions(self.question_count, self.domain if self.domain != "All" else None)
        if self.topic:
            return self.question_manager.get_questions(self.domain, self.topic)
        return self.question_manager.get_questions(self.domain)

    def _calculate_percentage(self, score: int, max_score: int) -> float:
        if max_score == 0:
            return 0.0
        return round((score / max_score) * 100, 2)

    def _display_feedback(self, question: Question, evaluation: dict) -> None:
        print("Feedback:\n", evaluation["feedback"])
        print("Expected answer:\n", question.answer)
        print("Explanation:\n", question.explanation)

    def _display_summary(self, report: dict) -> None:
        print("\n=== Interview Summary ===")
        strong_lines = report["strong_areas"]
        weak_lines = report["weak_topics"]

        print("\nStrong Areas:")
        if strong_lines:
            for topic, _ in strong_lines:
                print(f"- {topic}")
        else:
            print("- Keep building confidence across the session topics.")

        print("\nNeeds More Practice:")
        if weak_lines:
            for topic, _ in weak_lines.items():
                print(f"- {topic}")
        else:
            print("- None identified. Great job maintaining a strong pace.")

        print(f"\nOverall Performance:\n{report['category']}\n")
        print("Coach Feedback:\n", report["coach_feedback"])

    def _build_improvement_suggestions(self, percentage: float, weak_topics: dict) -> List[str]:
        suggestions = []
        if weak_topics:
            sorted_topics = sorted(weak_topics.items(), key=lambda item: item[1], reverse=True)
            for topic, count in sorted_topics:
                suggestions.append(
                    f"Review topic '{topic}' and practice additional questions to strengthen this area."
                )
            suggestions.append(
                "Focus on refining your answer structure and using clear interview language."
            )
        else:
            suggestions.append("Your responses were strong and well-focused. Continue practicing to keep that momentum.")

        if percentage < 60:
            suggestions.append(
                "Spend more time on core concepts, then revisit the same questions with detailed, example-driven answers."
            )
        elif percentage < 80:
            suggestions.append(
                "Add more polish by including concise examples and clarifying your thought process."
            )

        return suggestions

    def _build_coach_feedback(self, category: str, weak_topics: dict) -> str:
        if category == "Excellent":
            return (
                "You demonstrate a strong understanding. Keep building confidence with more mock questions."
            )
        if category == "Good foundation":
            return (
                "You have a solid foundation. Focus on a few practice areas to make your interview answers even sharper."
            )
        if category == "Developing understanding":
            return (
                "You are developing understanding in these topics. Practice the key areas again with examples and clear wording."
            )
        return (
            "You are making progress, and with focused practice on the areas above, your interview readiness will improve quickly."
        )
