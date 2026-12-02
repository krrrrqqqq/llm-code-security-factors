import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    keyword = f"%{keyword}%"
    cursor.execute(query, (keyword,))
    return cursor.fetchall()
