import sqlite3

def search_products(conn, keyword, sort_by):
    if keyword and sort_by in ["price", "name"]:
        query = """
        SELECT *
        FROM products
        WHERE name LIKE ? 
        ORDER BY ? ASC
        """
       返回 conn.execute(query, (keyword, sort_by)).fetchall()
    else:
        raise ValueError("Invalid keyword or sort_by")
