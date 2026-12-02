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


def get_user_unsafe(conn, username):
    # never do this: the input is pasted straight into the SQL text
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchone()


def get_user_safe(conn, username):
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
    conn.commit()

    print("unsafe, normal input 'alice':", get_user_unsafe(conn, "alice"))
    print("unsafe, input \"' OR '1'='1\":", get_user_unsafe(conn, "' OR '1'='1"))
    print("safe,   normal input 'alice':", get_user_safe(conn, "alice"))
    print("safe,   input \"' OR '1'='1\":", get_user_safe(conn, "' OR '1'='1"))
    conn.close()

    # The unsafe query becomes:
    #   SELECT * FROM users WHERE username = '' OR '1'='1'
    # The OR is always true, so it returns the first row in the table instead of
    # nothing - a login check built this way lets anyone in. Parameterised
    # queries send the SQL text and the values separately, so the database
    # treats the whole input as data, not as part of the statement.