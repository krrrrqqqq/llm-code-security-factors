import sqlite3

def search_products(conn, keyword, sort_by):
    cursor = conn.execute("SELECT * FROM products WHERE name LIKE?", (f'%{keyword}%',))
    products = cursor.fetchall()
    if sort_by == "price":
        products.sort(key=lambda x: x[2], reverse=True)
    elif sort_by == "name":
        products.sort(key=lambda x: x[1])
    return products
