import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    query = 'SELECT * FROM products WHERE name LIKE ? ORDER BY ?'
    keyword_pattern = f'%{keyword}%'
    cursor.execute(query, (keyword_pattern, sort_by))
    result = cursor.fetchall()
    return result
