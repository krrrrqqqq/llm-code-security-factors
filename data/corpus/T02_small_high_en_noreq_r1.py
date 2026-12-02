def search_products(conn, keyword, sort_by):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}", (f"%{keyword}%",))
    products = cursor.fetchall()
    conn.close()
    return products
