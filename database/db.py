import sqlite3

from config import DB_PATH

db = sqlite3.connect(DB_PATH)
db.executescript("""
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT);
CREATE TABLE IF NOT EXISTS letters (id INTEGER PRIMARY KEY, sender INTEGER, recipient INTEGER);
CREATE TABLE IF NOT EXISTS blocks (recipient INTEGER, sender INTEGER, UNIQUE(recipient, sender));
""")


def save_user(user):
    username = user.username.lower() if user.username else None
    with db:
        # a username may have moved to another person
        db.execute("UPDATE users SET username = NULL WHERE username = ?", (username,))
        db.execute(
            "INSERT INTO users VALUES (?, ?) ON CONFLICT(id) DO UPDATE SET username = excluded.username",
            (user.id, username),
        )


def find_user(username: str) -> int | None:
    row = db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    return row[0] if row else None


def is_blocked(recipient: int, sender: int) -> bool:
    query = "SELECT 1 FROM blocks WHERE recipient = ? AND sender = ?"
    return db.execute(query, (recipient, sender)).fetchone() is not None


def add_letter(sender: int, recipient: int) -> int:
    with db:
        return db.execute("INSERT INTO letters (sender, recipient) VALUES (?, ?)", (sender, recipient)).lastrowid


def block_sender(recipient: int, letter_id: int) -> bool:
    row = db.execute("SELECT sender FROM letters WHERE id = ? AND recipient = ?", (letter_id, recipient)).fetchone()
    if not row:
        return False
    with db:
        db.execute("INSERT OR IGNORE INTO blocks VALUES (?, ?)", (recipient, row[0]))
    return True
