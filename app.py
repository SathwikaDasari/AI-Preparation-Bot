import streamlit as st
from pathlib import Path

from assistant import LearningAssistant
from database import ChatDatabase
from knowledge_base import KnowledgeBase

DATA_DIR = Path(__file__).parent / "data"
DB_PATH = Path(__file__).parent / "chat_history.db"

st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🤝",
    layout="wide",
)

kb = KnowledgeBase(DATA_DIR)
assistant = LearningAssistant(kb)
chat_db = ChatDatabase(DB_PATH)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    st.session_state.last_topic = None
    st.session_state.quiz_item = None
    st.session_state.quiz_question = None
    st.session_state.quiz_answer = ""

with st.sidebar:
    st.title("AI Learning Assistant")
    page = st.radio(
        "Choose a mode",
        ["Home", "Learn Concepts", "Learning Roadmaps", "Project Ideas", "Quiz Practice"],
    )

st.title("AI Learning Assistant for Placement Preparation")
st.markdown(
    "Use this friendly mentor to learn concepts, discover project ideas, build roadmaps, and practice quiz-style learning."
)

if page == "Home":
    st.subheader("Ask a question naturally")
    with st.form(key="chat_form", clear_on_submit=True):
        user_message = st.text_input("Type your question here")
        submit = st.form_submit_button("Send")

    if submit and user_message:
        response = assistant.respond(user_message, st.session_state.last_topic)
        st.session_state.chat_history.append(("You", user_message))
        st.session_state.chat_history.append(("Assistant", response["response"]))
        st.session_state.last_topic = response.get("topic")
        chat_db.save_chat("Home", user_message, response["response"], response.get("topic"))

    for speaker, text in st.session_state.chat_history:
        if speaker == "You":
            st.markdown(f"**{speaker}:** {text}")
        else:
            st.markdown(f"**{speaker}:** {text}")

elif page == "Learn Concepts":
    st.subheader("Explore placement-focused concepts")
    domain = st.selectbox("Choose a domain", kb.get_domains())
    search_term = st.text_input("Search for a concept or keyword")
    if st.button("Find Concept") and search_term:
        item = kb.search_concept(search_term, domain)
        if item:
            st.markdown(f"### {item.concept}")
            st.write(item.explanation)
            st.write("**Beginner Explanation:**")
            st.write(item.beginner_explanation)
            st.write("**Example:**")
            st.write(item.example)
            st.write("**Placement Tip:**")
            st.write(item.interview_tip)
            st.write("**Related Topics:**")
            st.write(", ".join(item.related_topics) if item.related_topics else "None")
        else:
            st.info("No matching concept found. Try a different phrase or browse the available topics.")

    st.markdown("---")
    st.subheader(f"Browse {domain} topics")
    for item in kb.get_domain_items(domain):
        with st.expander(item.concept):
            st.write(item.beginner_explanation)
            st.write("**Example:**")
            st.write(item.example)
            st.write("**Placement Tip:**")
            st.write(item.interview_tip)
            st.write("**Related Topics:**")
            st.write(", ".join(item.related_topics) if item.related_topics else "None")

elif page == "Learning Roadmaps":
    st.subheader("Create a personalized learning roadmap")
    goal = st.text_input("What do you want to learn or prepare for?")
    if st.button("Generate Roadmap") and goal:
        roadmap = assistant.generate_roadmap(goal)
        st.write(roadmap)

elif page == "Project Ideas":
    st.subheader("Get a project idea for placement preparation")
    domain = st.selectbox("Pick a domain", kb.get_domains())
    if st.button("Suggest a Project"):
        idea = assistant.suggest_project(domain)
        st.markdown(f"### {idea['title']}")
        st.write(f"**Description:** {idea['description']}")
        st.write(f"**Features:** {idea['features']}")
        st.write(f"**Difficulty:** {idea['difficulty']}")
        st.write(f"**Tech Stack:** {idea['tech_stack']}")

elif page == "Quiz Practice":
    st.subheader("Practice with friendly quiz prompts")
    domain = st.selectbox("Choose a quiz domain", ["All"] + kb.get_domains())
    if st.button("New Question"):
        quiz = assistant.generate_quiz_question(domain)
        st.session_state.quiz_item = quiz
        st.session_state.quiz_question = quiz["prompt"]
        st.session_state.quiz_answer = ""

    if st.session_state.quiz_question:
        st.write(f"**Question:** {st.session_state.quiz_question}")
        st.session_state.quiz_answer = st.text_area("Your answer", value=st.session_state.quiz_answer)
        if st.button("Submit Answer"):
            explanation = assistant.review_quiz_answer(st.session_state.quiz_item)
            st.success("Great attempt! Here’s the learning insight:")
            st.write(explanation)
            st.write("Keep practicing with more questions to build your confidence.")
