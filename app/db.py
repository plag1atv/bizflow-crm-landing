import os
import sqlite3
from flask import current_app, g


def get_db() -> sqlite3.Connection:
    """
    Возвращает соединение с SQLite, храним в g (на запрос).
    """
    if "db" not in g:
        db_path = current_app.config["DATABASE"]
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    """
    Закрывает соединение в конце запроса.
    """
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """
    Создаёт таблицы, если их нет.
    """
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            company TEXT,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        )
        """
    )
    db.commit()