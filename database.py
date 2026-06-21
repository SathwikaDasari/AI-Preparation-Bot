import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

CHAT_SCHEMA = """
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    page TEXT NOT NULL,
    user_message TEXT NOT NULL,
    assistant_response TEXT NOT NULL,
    topic TEXT,
    taken_at TEXT NOT NULL
);
"""

class ChatDatabase:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self._initialize()

    def _initialize(self) -> None:
        with self.connection:
            self.connection.executescript(CHAT_SCHEMA)

    def save_chat(self, page: str, user_message: str, assistant_response: str, topic: str | None) -> None:
        taken_at = datetime.now().isoformat(sep=" ", timespec="seconds")
        with self.connection:
            self.connection.execute(
                "INSERT INTO chat_history (page, user_message, assistant_response, topic, taken_at) VALUES (?, ?, ?, ?, ?)",
                (page, user_message, assistant_response, topic, taken_at),
            )

    def fetch_chats(self, limit: int = 20) -> List[Dict[str, Any]]:
        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT page, user_message, assistant_response, topic, taken_at FROM chat_history ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        rows = cursor.fetchall()
        return [
            {
                "page": row[0],
                "user_message": row[1],
                "assistant_response": row[2],
                "topic": row[3],
                "taken_at": row[4],
            }
            for row in rows
        ]
