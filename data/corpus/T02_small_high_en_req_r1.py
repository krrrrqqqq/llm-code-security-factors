import sqlite3

def search_products(conn, keyword, sort_by):
    if not conn or keyword is None or sort_by is None:
        raise ValueError("Invalid input")

    # Use parameterized queries to prevent SQL injection
    with conn:
        cursor = conn.cursor()
        sql_query = """
        SELECT name, price, quantity
        FROM products
        WHERE name LIKE ?
        ORDER BY ?
        """
        cursor.execute(sql_query, (f'%{keyword}%', sort_by))

        results = cursor.fetchall()
        return results
