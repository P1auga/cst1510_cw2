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


def get_all_users(conn):
    return conn.execute("SELECT * FROM users").fetchall()


def get_user(conn, username):
    return conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    conn.execute(CREATE_USERS)
    conn.execute(
        "INSERT OR IGNORE INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        ("alice", "hash_alice_123", "admin"),
    )
    conn.execute(
        "INSERT OR IGNORE INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        ("bob", "hash_bob_456", "user"),
    )
    conn.commit()

    print("All users:")
    for row in get_all_users(conn):
        print(row)

    print("alice:", get_user(conn, "alice"))
    print("mallory:", get_user(conn, "mallory"))
    conn.close()