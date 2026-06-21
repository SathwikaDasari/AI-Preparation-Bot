# AI Learning Assistant for Placement Preparation

This project is a friendly AI-powered learning assistant designed to help placement preparation across multiple technical domains.

## Features

- Conversational chat interface for natural questions
- Friendly mentor-style responses with simple explanations and real-world analogies
- Multi-domain knowledge base: Python, Java, SQL, AWS, DSA, DBMS
- Streamlit UI with pages for:
  - Home chat assistant
  - Learn Concepts
  - Learning Roadmaps
  - Project Ideas
  - Quiz Practice
- JSON knowledge base for modular content
- SQLite chat history storage for conversation records
- Modular architecture ready for future AI API integration

## Project Structure

- `app.py`: Streamlit app entrypoint
- `assistant.py`: Learning assistant logic and response generation
- `knowledge_base.py`: JSON knowledge base loader and search utility
- `database.py`: SQLite chat history store
- `models/concept.py`: Concept data model
- `data/`: JSON domain knowledge files
- `tests/`: Automated tests for the assistant and database

## Setup

1. Ensure Python 3.10+ is installed.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

## Using the Assistant

- Use the `Home` page to ask natural questions about concepts.
- Use `Learn Concepts` to explore domain knowledge with examples and interview tips.
- Use `Learning Roadmaps` to generate study plans.
- Use `Project Ideas` to get placement-focused project suggestions.
- Use `Quiz Practice` for friendly concept recall and review.

## Knowledge Base Format

Each domain file in `data/` contains a list of concept entries with:

- `topic`
- `concept`
- `explanation`
- `beginner_explanation`
- `example`
- `interview_tip`
- `related_topics`

Example:

```json
{
  "topic": "OOP",
  "concept": "Polymorphism",
  "explanation": "Polymorphism means the same method behaves differently depending on the object.",
  "beginner_explanation": "It lets code use the same name for different actions.",
  "example": "A remote control works with many devices, but the action depends on the device.",
  "interview_tip": "Mention method overriding and real-world analogies.",
  "related_topics": ["Inheritance", "Abstraction"]
}
```

## Testing

Run tests with:

```bash
pytest
```
