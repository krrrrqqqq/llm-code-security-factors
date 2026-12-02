import sqlite3


def get_user(db_path, username):
    with sqlite3.connect(db_path) as conn:
        cur = conn.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cur.fetchone()
