import sqlite3
from sqlite3 import Error

def get_user(db_path, username):
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        return user
    except Error as e:
        print(f"The error '{e}' occurred")
    finally:
        if connection:
            connection.close()
    return None
