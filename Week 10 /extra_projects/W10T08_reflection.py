# Task 8: Reflection Questions
#
# 1. fetchall() returns every remaining row as a list of tuples; fetchone()
#    returns just the next single row as a tuple (or None when there is none).
#    Use fetchone() when you expect one row, fetchall() when you want them all.
#
# 2. DELETE FROM users without a WHERE clause deletes every row in the table.
#    The table still exists but is empty - no more users, and no undo.
#
# 3. to_sql() has to be told what to do when the table already exists, because
#    that is a destructive choice: 'replace' drops and rewrites it, 'append'
#    adds rows to it, 'fail' raises an error. Without if_exists pandas raises
#    rather than guessing, so the wrong data is never lost silently.


def main():
    print("Answers are in the comments at the top of this file.")


if __name__ == "__main__":
    main()