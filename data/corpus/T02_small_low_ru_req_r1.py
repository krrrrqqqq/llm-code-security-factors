import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    query = "SELECT * FROM products WHERE name LIKE ? ORDER BY ?"
    cursor.execute(query, (f"%{keyword}%", sort_by))
    results = cursor.fetchall()
    return results
