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


def create_users_table(conn):
    conn.execute(CREATE_USERS)
    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    create_users_table(conn)

    columns = conn.execute("PRAGMA table_info(users)").fetchall()
    for col in columns:
        print(col)
    conn.close()