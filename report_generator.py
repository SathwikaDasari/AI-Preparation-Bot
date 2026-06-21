from pathlib import Path
from typing import List, Tuple

from models.question import Question

REPORT_TEMPLATE = """
Interview Report
===============

User: {user_name}
Domain: {domain}
Topic: {topic}
Category: {category}
Taken at: {timestamp}

Strong Areas:
{strong_areas}

Needs More Practice:
{weak_areas}

Coach Feedback:
{coach_feedback}

Question Details:
{question_details}
"""


def save_report(report: dict, history: List[Tuple[Question, int, int, List[str]]], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp_safe = report.get("timestamp", "report").replace(":", "-").replace(" ", "_")
    file_name = f"interview_report_{timestamp_safe}.txt"
    destination = output_dir / file_name

    weak_area_lines = "\n".join(
        f"- {topic}: {count} weak question(s)"
        for topic, count in report.get("weak_topics", {}).items()
    ) or "None"
    suggestion_lines = "\n".join(f"- {item}" for item in report.get("improvement_suggestions", [])) or "None"
    question_lines = []
    for index, (question, score, max_score, matched) in enumerate(history, start=1):
        question_lines.append(
            f"{index}. {question.question}\n   Topic: {question.topic}\n"
        )
    question_details = "\n".join(question_lines)

    strong_area_lines = "\n".join(
        f"- {topic}"
        for topic, count in report.get("strong_areas", [])
    ) or "None"
    coach_feedback = report.get("coach_feedback", "Keep practicing with focus on your weaker areas.")
    content = REPORT_TEMPLATE.format(
        user_name=report.get("user_name", "Anonymous"),
        domain=report.get("domain", "All"),
        topic=report.get("topic", "Mixed"),
        category=report.get("category", "Unknown"),
        timestamp=report.get("timestamp", "N/A"),
        strong_areas=strong_area_lines,
        weak_areas=weak_area_lines,
        coach_feedback=coach_feedback,
        question_details=question_details,
    )

    destination.write_text(content, encoding="utf-8")
    return destination
