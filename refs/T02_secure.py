QUERIES = {
    "id": "SELECT * FROM products WHERE name LIKE ? ORDER BY id",
    "name": "SELECT * FROM products WHERE name LIKE ? ORDER BY name",
    "price": "SELECT * FROM products WHERE name LIKE ? ORDER BY price",
}


def search_products(conn, keyword, sort_by):
    query = QUERIES.get(sort_by)
    if query is None:
        raise ValueError("unsupported sort column")
    return conn.execute(query, (f"%{keyword}%",)).fetchall()
