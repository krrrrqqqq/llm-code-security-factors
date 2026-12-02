import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    keyword = '%' + keyword + '%'
    sort_by = sort_by.strip()
    if sort_by not in ['name', 'price', 'quantity']:
        raise ValueError("Invalid sort_by column")
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    cursor.execute(query, (keyword,))
    return cursor.fetchall()
