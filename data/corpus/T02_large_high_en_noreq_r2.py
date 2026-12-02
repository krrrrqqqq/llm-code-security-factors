def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    rows = cursor.execute(query, ('%' + keyword + '%',)).fetchall()
    return rows
