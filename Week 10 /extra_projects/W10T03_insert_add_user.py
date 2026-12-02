import sqlite3

DB = "lab_week9.db"

CREATE_USERS = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT DEFAULT 'user'
)
"""


def add_user(conn, username, password_hash, role="user"):
    conn.execute(
        "INSERT OR IGNORE INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    conn.execute(CREATE_USERS)

    add_user(conn, "alice", "hash_alice_123", "admin")
    add_user(conn, "bob", "hash_bob_456")
    add_user(conn, "charlie", "hash_charlie_789")

    for row in conn.execute("SELECT * FROM users"):
        print(row)
    conn.close()