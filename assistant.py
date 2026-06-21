import random
from typing import Dict, List, Optional

from knowledge_base import KnowledgeBase
from models.concept import ConceptItem

class LearningAssistant:
    def __init__(self, knowledge_base: KnowledgeBase, llm_client: Optional[object] = None):
        self.kb = knowledge_base
        self.llm_client = llm_client

    def respond(self, message: str, last_topic: Optional[str] = None) -> Dict[str, Optional[str]]:
        normalized = message.strip().lower()
        domain = self._detect_domain(normalized) or last_topic

        if any(keyword in normalized for keyword in ["roadmap", "plan", "prepare", "path"]):
            response = self.generate_roadmap(message)
            return {"response": response, "topic": domain, "intent": "roadmap"}

        if any(keyword in normalized for keyword in ["project", "suggest", "idea", "build"]):
            domain = self._detect_domain(normalized) or "Python"
            idea = self.suggest_project(domain)
            return {"response": self._format_project_response(idea), "topic": domain, "intent": "project"}

        if any(keyword in normalized for keyword in ["quiz", "question", "ask me"]) or normalized.endswith("?"):
            concept_item = self.kb.search_concept(message, domain)
            if concept_item and any(term in normalized for term in ["quiz", "question"]):
                quiz = self.generate_quiz_question(domain)
                return {"response": quiz["prompt"], "topic": quiz["topic"], "intent": "quiz"}

        item = self.kb.search_concept(message, domain)
        if item:
            return {"response": self._format_concept_response(item), "topic": item.topic, "intent": "concept"}

        if last_topic:
            item = self.kb.get_concept_by_topic(last_topic, domain)
            if item:
                return {"response": self._format_concept_response(item), "topic": item.topic, "intent": "follow_up"}

        return {
            "response": (
                "I’m here to help with placement preparation in Python, Java, SQL, AWS, DSA, and DBMS. "
                "Try asking about a concept, a learning roadmap, a project idea, or quiz practice."
            ),
            "topic": domain,
            "intent": "fallback",
        }

    def generate_roadmap(self, goal: str) -> str:
        domain = self._detect_domain(goal) or self._detect_learning_goal(goal)
        steps = self._roadmap_for_domain(domain)
        lines = [f"Step {index + 1}: {step}" for index, step in enumerate(steps)]
        return "Here’s a helpful learning roadmap for your goal:\n\n" + "\n".join(lines)

    def suggest_project(self, domain: str) -> Dict[str, str]:
        domain = domain.title()
        ideas = {
            "Python": {
                "title": "Personal Finance Tracker",
                "description": (
                    "Build a personal finance tracker that helps users log income, expenses, and savings goals."
                ),
                "features": "Expense categories, monthly reports, budget alerts, and CSV export.",
                "difficulty": "Beginner to Intermediate",
                "tech_stack": "Python, Streamlit, SQLite",
            },
            "Java": {
                "title": "Task Manager App",
                "description": (
                    "Create a task manager with project, task, and deadline tracking features."
                ),
                "features": "Create/edit tasks, categorize by project, and set reminders.",
                "difficulty": "Intermediate",
                "tech_stack": "Java, JavaFX, SQLite",
            },
            "SQL": {
                "title": "Movie Recommendation Database",
                "description": (
                    "Design a database for movies, users, ratings, and recommendations."
                ),
                "features": "Normalized schema, query examples, and report generation.",
                "difficulty": "Intermediate",
                "tech_stack": "SQL, PostgreSQL, Python",
            },
            "Aws": {
                "title": "Serverless File Processor",
                "description": (
                    "Build a serverless pipeline to upload files, process them, and store results."
                ),
                "features": "S3 storage, Lambda processing, and CloudWatch logging.",
                "difficulty": "Intermediate",
                "tech_stack": "AWS Lambda, S3, IAM, DynamoDB",
            },
            "Dsa": {
                "title": "Algorithm Explorer",
                "description": (
                    "Create a learning tool that demonstrates sorting and searching algorithms visually."
                ),
                "features": "Animated algorithm steps, complexity notes, and practice problems.",
                "difficulty": "Intermediate",
                "tech_stack": "Python, Streamlit, JavaScript",
            },
            "Dbms": {
                "title": "Inventory Management System",
                "description": (
                    "Build an inventory system to track items, suppliers, and stock levels."
                ),
                "features": "CRUD operations, reporting, and SQL queries.",
                "difficulty": "Intermediate",
                "tech_stack": "SQL, Python, Flask",
            },
        }
        return ideas.get(domain, ideas["Python"])

    def generate_quiz_question(self, domain: Optional[str] = None) -> Dict[str, str]:
        domain = domain.title() if domain else "All"
        candidates = self.kb.get_domain_items(domain) if domain != "All" else self.kb.items
        if not candidates:
            candidates = self.kb.items
        item = random.choice(candidates)
        prompt = f"Explain the concept of {item.concept} in simple terms."
        return {"prompt": prompt, "answer": item.explanation, "topic": item.topic, "item": item}

    def review_quiz_answer(self, quiz_item: Dict[str, str]) -> str:
        item = quiz_item.get("item")
        if not isinstance(item, ConceptItem):
            return "Nice effort! Keep exploring concepts and ask me for another quiz anytime."
        return (
            f"Let’s review {item.concept}: {item.explanation}\n\n"
            f"Example: {item.example}\n\n"
            f"Interview tip: {item.interview_tip}"
        )

    def _format_concept_response(self, item: ConceptItem) -> str:
        related = ", ".join(item.related_topics) if item.related_topics else "None"
        return (
            f"{item.concept}: {item.explanation}\n\n"
            f"In simpler terms: {item.beginner_explanation}\n\n"
            f"Example: {item.example}\n\n"
            f"Placement Tip: {item.interview_tip}\n\n"
            f"Related topics: {related}"
        )

    def _detect_domain(self, text: str) -> Optional[str]:
        for domain in self.kb.get_domains():
            if domain.lower() in text:
                return domain
        return None

    def _detect_learning_goal(self, text: str) -> Optional[str]:
        domain_keywords = {
            "Python": ["python", "django", "flask"],
            "Java": ["java", "spring", "jvm"],
            "Sql": ["sql", "database", "dbms", "postgres", "mysql"],
            "Aws": ["aws", "amazon web services", "lambda", "s3"],
            "Dsa": ["dsa", "data structures", "algorithms", "leetcode"],
            "Dbms": ["dbms", "database management", "normalization"],
        }
        for domain, keywords in domain_keywords.items():
            if any(keyword in text for keyword in keywords):
                return domain
        return None

    def _roadmap_for_domain(self, domain: Optional[str]) -> List[str]:
        domain = domain.title() if domain else "General"
        roadmaps = {
            "Python": [
                "Learn Python basics and syntax.",
                "Practice data structures and control flow.",
                "Build small scripts and projects.",
                "Explore web frameworks like Flask or Django.",
                "Prepare placement projects and interview questions.",
            ],
            "Java": [
                "Master Java syntax and object-oriented programming.",
                "Understand collections and exception handling.",
                "Work with Java libraries and build small applications.",
                "Learn Spring Boot and REST API development.",
                "Practice coding challenges and design questions.",
            ],
            "Sql": [
                "Understand SQL queries and data manipulation.",
                "Practice joins, aggregations, and subqueries.",
                "Learn database design and normalization.",
                "Explore indexing and performance tuning.",
                "Build real data models and query reports.",
            ],
            "Aws": [
                "Start with AWS fundamentals and IAM security.",
                "Learn EC2, S3, and networking basics.",
                "Explore serverless tools like Lambda and API Gateway.",
                "Practice building cloud workflows and storage solutions.",
                "Prepare with real AWS project examples and use cases.",
            ],
            "Dsa": [
                "Learn common data structures like arrays and linked lists.",
                "Study searching and sorting algorithms.",
                "Practice problem-solving patterns and complexity analysis.",
                "Use online challenges to strengthen coding skills.",
                "Prepare placement questions with clear explanations."
            ],
            "Dbms": [
                "Learn relational database concepts and schema design.",
                "Practice SQL queries and data integrity rules.",
                "Understand transactions, indexing, and normalization.",
                "Explore ER diagrams and database architecture.",
                "Build a sample database-backed application."
            ],
            "General": [
                "Start with core concepts of your chosen domain.",
                "Practice with examples and small projects.",
                "Focus on clear explanations and real-world analogies.",
                "Review common placement interview topics.",
                "Build confidence by teaching concepts to someone else."
            ],
        }
        return roadmaps.get(domain, roadmaps["General"])

    def _format_project_response(self, idea: dict) -> str:
        return (
            f"Project: {idea['title']}\n\n"
            f"Description: {idea['description']}\n\n"
            f"Features: {idea['features']}\n\n"
            f"Difficulty: {idea['difficulty']}\n\n"
            f"Tech Stack: {idea['tech_stack']}"
        )
