def search_products(conn, keyword, sort_by):
    query = "SELECT * FROM products WHERE name LIKE '%" + keyword + "%' ORDER BY " + sort_by
    return conn.execute(query).fetchall()
