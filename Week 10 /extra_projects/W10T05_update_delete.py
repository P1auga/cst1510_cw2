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


def update_role(conn, username, new_role):
    conn.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()


def delete_user(conn, username):
    conn.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    conn.execute(CREATE_USERS)
    conn.executemany(
        "INSERT OR IGNORE INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        [
            ("ed", "hash_ed_123", "admin"),
            ("bob", "hash_bob_456", "user"),
            ("charlie", "hash_charlie_789", "user"),
        ],
    )
    conn.commit()

    update_role(conn, "bob", "moderator")
    delete_user(conn, "charlie")

    print("Remaining users:")
    for row in conn.execute("SELECT * FROM users"):
        print(row)
    conn.close()
