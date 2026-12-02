import sqlite3

def search_products(conn, keyword, sort_by):
    conn.set_trace_callback(print)  # Установка проконтроля над запросами
    try:
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM products WHERE name LIKE '%{keyword}%' ORDER BY {sort_by}")
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return []
    finally:
        cursor.close()
