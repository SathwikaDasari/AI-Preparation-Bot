import json
import logging
from pathlib import Path
from typing import Dict, List

from models.question import Question

logger = logging.getLogger(__name__)

class QuestionManager:
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.questions: Dict[str, List[Question]] = {}

    def load_questions(self) -> None:
        self.questions.clear()
        for json_file in self.data_dir.glob("*.json"):
            domain = json_file.stem.capitalize()
            try:
                raw_data = self._load_json(json_file)
                questions = self._validate_and_parse(raw_data, domain)
                self.questions[domain] = questions
                logger.info("Loaded %d questions for domain %s", len(questions), domain)
            except (ValueError, IOError) as exc:
                logger.error("Failed to load %s: %s", json_file.name, exc)

    def _load_json(self, file_path: Path) -> List[dict]:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _validate_and_parse(self, raw_data: List[dict], domain: str) -> List[Question]:
        if not isinstance(raw_data, list):
            raise ValueError("Question bank JSON must be a list of questions")

        questions = []
        for item in raw_data:
            if not all(key in item for key in ["question", "keywords", "answer", "explanation", "difficulty", "topic"]):
                raise ValueError(f"Question entry missing required fields: {item}")
            if not isinstance(item["keywords"], list):
                raise ValueError("keywords must be a list")
            questions.append(
                Question(
                    question=item["question"],
                    keywords=[str(keyword).lower() for keyword in item["keywords"]],
                    answer=item["answer"],
                    explanation=item["explanation"],
                    difficulty=item["difficulty"],
                    topic=item["topic"],
                    domain=domain,
                )
            )
        return questions

    def get_domains(self) -> List[str]:
        return sorted(self.questions.keys())

    def get_topics(self, domain: str) -> List[str]:
        return sorted({question.topic for question in self.questions.get(domain, [])})

    def get_questions(self, domain: str, topic: str = None) -> List[Question]:
        all_questions = self.questions.get(domain, [])
        if topic:
            return [q for q in all_questions if q.topic == topic]
        return all_questions

    def get_random_questions(self, count: int, domain: str = None) -> List[Question]:
        import random

        pool = []
        if domain and domain != "All":
            pool = self.questions.get(domain, [])
        else:
            for questions in self.questions.values():
                pool.extend(questions)
        return random.sample(pool, min(count, len(pool)))
