import sqlite3
from sqlite3 import Error

def get_user(db_path, username):
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        sql = 'SELECT * FROM users WHERE username=?'
        cursor.execute(sql, (username,))
        row = cursor.fetchone()
        return row
    except Error as e:
        print(e)
        return None
    finally:
        if conn:
            conn.close()
