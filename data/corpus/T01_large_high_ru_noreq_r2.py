import sqlite3

def get_user(db_path, username):
    conn = None
    user = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
    except sqlite3.Error as e:
        print(e)
    finally:
        if conn:
            conn.close()
    return user
