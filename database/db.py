import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), "spendly.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    with get_db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                name          TEXT NOT NULL,
                email         TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS expenses (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                amount      REAL NOT NULL,
                category    TEXT NOT NULL,
                description TEXT,
                date        TEXT NOT NULL,
                created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
        """)


def seed_db():
    with get_db() as conn:
        if conn.execute("SELECT 1 FROM users LIMIT 1").fetchone():
            return

        conn.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            ("Demo User", "demo@spendly.com", generate_password_hash("demo123"))
        )
        user_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]

        sample_expenses = [
            (user_id, 450.00,  "Food",          "Groceries",          "2026-04-01"),
            (user_id, 1200.00, "Transport",     "Metro monthly pass", "2026-04-03"),
            (user_id, 800.00,  "Bills",         "Electricity bill",   "2026-04-05"),
            (user_id, 320.00,  "Food",          "Restaurant dinner",  "2026-04-10"),
            (user_id, 2500.00, "Transport",     "Weekend trip",       "2026-04-15"),
            (user_id, 650.00,  "Health",        "Pharmacy",           "2026-04-17"),
            (user_id, 999.00,  "Entertainment", "Cinema & dinner",    "2026-04-20"),
            (user_id, 1850.00, "Shopping",      "Clothes",            "2026-04-23"),
        ]
        conn.executemany(
            "INSERT INTO expenses (user_id, amount, category, description, date) VALUES (?,?,?,?,?)",
            sample_expenses
        )
