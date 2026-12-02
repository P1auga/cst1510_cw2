import os
import sqlite3

DB = "lab_week9.db"


def create_database(path=DB):
    # recreate so the file starts empty every run
    if os.path.exists(path):
        os.remove(path)
    return sqlite3.connect(path)


if __name__ == "__main__":
    conn = create_database()
    print("Connected to", DB)
    print("SQLite version:", sqlite3.sqlite_version)
    conn.close()