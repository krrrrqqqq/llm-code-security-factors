import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    cursor.execute(query, ('%' + keyword + '%',))
    result = cursor.fetchall()
    return result
