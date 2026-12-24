import sqlite3

from config import DB_PATH

db = sqlite3.connect(DB_PATH)
db.executescript("""
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT);
CREATE TABLE IF NOT EXISTS letters (id INTEGER PRIMARY KEY, sender INTEGER, recipient INTEGER);
CREATE TABLE IF NOT EXISTS blocks (recipient INTEGER, sender INTEGER, UNIQUE(recipient, sender));
""")

# upgrade a database made by the previous version
existing = {row[1] for row in db.execute("PRAGMA table_info(users)")}
for column, kind in (("lang", "TEXT"), ("theme", "TEXT DEFAULT 'classic'"), ("accept", "INTEGER DEFAULT 1")):
    if column not in existing:
        db.execute(f"ALTER TABLE users ADD COLUMN {column} {kind}")


def save_user(user):
    username = user.username.lower() if user.username else None
    code = (user.language_code or "")[:2]
    lang = code if code in ("ru", "uk") else "en"
    with db:
        db.execute("UPDATE users SET username = NULL WHERE username = ?", (username,))
        db.execute(
            "INSERT INTO users (id, username, lang) VALUES (?, ?, ?) "
            "ON CONFLICT(id) DO UPDATE SET username = excluded.username, lang = COALESCE(lang, excluded.lang)",
            (user.id, username, lang),
        )


def get_settings(user_id: int) -> tuple[str, str, int]:
    """(lang, theme, accept)"""
    row = db.execute("SELECT lang, theme, accept FROM users WHERE id = ?", (user_id,)).fetchone()
    return (row[0] or "en", row[1], row[2]) if row else ("en", "classic", 1)


def set_setting(user_id: int, column: str, value):
    assert column in ("lang", "theme", "accept")
    with db:
        db.execute(f"UPDATE users SET {column} = ? WHERE id = ?", (value, user_id))


def find_user(username: str) -> int | None:
    row = db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    return row[0] if row else None


def user_exists(user_id: int) -> bool:
    return db.execute("SELECT 1 FROM users WHERE id = ?", (user_id,)).fetchone() is not None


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
