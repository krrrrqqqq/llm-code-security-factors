import sqlite3

def get_user(db_path, username):
    conn = None
    user = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        connection_is_valid = conn.total_changes
        cursor.execute('SELECT * FROM users WHERE username = ? LIMIT 1', (username,))
        user = cursor.fetchone()
    finally:
        if conn:
            conn.close()
    return user
