from pathlib import Path

from database import ChatDatabase


def test_save_and_fetch_chat_history(tmp_path: Path):
    db_path = tmp_path / "chat_history.db"
    db = ChatDatabase(db_path)
    db.save_chat("Home", "What is Python?", "Python is a versatile language.", "Python")

    chats = db.fetch_chats()
    assert len(chats) == 1
    assert chats[0]["page"] == "Home"
    assert chats[0]["user_message"] == "What is Python?"
    assert chats[0]["assistant_response"] == "Python is a versatile language."
    assert chats[0]["topic"] == "Python"
