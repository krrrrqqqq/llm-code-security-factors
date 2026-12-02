def search_products(conn, keyword, sort_by):
    cur = conn.cursor()
    sql_query = f"SELECT * FROM products WHERE name LIKE '%{keyword}%' ORDER BY {sort_by}"
    cur.execute(sql_query)
    results = cur.fetchall()
    return results
