import json
from pathlib import Path
from typing import Dict, List, Optional

from models.concept import ConceptItem

class KnowledgeBase:
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.domains: List[str] = []
        self.items: List[ConceptItem] = []
        self._load_data()

    def _load_data(self) -> None:
        if not self.data_dir.exists():
            raise FileNotFoundError(f"Knowledge base directory not found: {self.data_dir}")

        for source_file in sorted(self.data_dir.glob("*.json")):
            domain = source_file.stem.replace("_", " ").title()
            try:
                raw_items = json.loads(source_file.read_text(encoding="utf-8"))
                for raw_item in raw_items:
                    item = ConceptItem(
                        domain=domain,
                        topic=raw_item.get("topic", "General"),
                        concept=raw_item.get("concept", "Unknown Concept"),
                        explanation=raw_item.get("explanation", ""),
                        beginner_explanation=raw_item.get("beginner_explanation", ""),
                        example=raw_item.get("example", ""),
                        interview_tip=raw_item.get("interview_tip", ""),
                        related_topics=raw_item.get("related_topics", []),
                    )
                    self.items.append(item)
                if domain not in self.domains:
                    self.domains.append(domain)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON in {source_file}: {exc}") from exc

    def get_domains(self) -> List[str]:
        return sorted(self.domains)

    def get_domain_items(self, domain: Optional[str] = None) -> List[ConceptItem]:
        if domain is None or domain.lower() == "all":
            return self.items
        return [item for item in self.items if item.domain.lower() == domain.lower()]

    def search_concept(self, query: str, domain: Optional[str] = None) -> Optional[ConceptItem]:
        normalized_query = query.strip().lower()
        if domain:
            candidates = [item for item in self.items if item.domain.lower() == domain.lower()]
        else:
            candidates = self.items

        if not normalized_query:
            return None

        matches: Dict[int, ConceptItem] = {}
        for item in candidates:
            text = " ".join([
                item.concept,
                item.topic,
                item.explanation,
                item.beginner_explanation,
                item.interview_tip,
                " ".join(item.related_topics),
            ]).lower()
            if normalized_query in text:
                score = text.count(normalized_query) + 1
                matches[score] = item

        if matches:
            best_score = max(matches.keys())
            return matches[best_score]

        query_tokens = normalized_query.split()
        for item in candidates:
            text = " ".join([
                item.concept,
                item.topic,
                item.explanation,
                item.beginner_explanation,
                item.interview_tip,
                " ".join(item.related_topics),
            ]).lower()
            matches_count = sum(1 for token in query_tokens if token in text)
            if matches_count > 0:
                matches[matches_count] = item

        if matches:
            best_score = max(matches.keys())
            return matches[best_score]

        return None

    def get_concept_by_topic(self, topic: str, domain: Optional[str] = None) -> Optional[ConceptItem]:
        normalized_topic = topic.strip().lower()
        candidates = self.get_domain_items(domain) if domain else self.items
        for item in candidates:
            if normalized_topic == item.topic.lower() or normalized_topic == item.concept.lower():
                return item
        return None

    def suggest_topics(self, domain: Optional[str] = None) -> List[str]:
        items = self.get_domain_items(domain) if domain else self.items
        topics = sorted({item.topic for item in items})
        return topics
