import sqlite3

def search_products(conn, keyword, sort_by):
    with conn:
        cursor = conn.cursor()
        # Определяем SQL-запрос
        if keyword:
            sql_query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
        else:
            sql_query = f"SELECT * FROM products ORDER BY {sort_by}"
        # Выполняем запрос
        cursor.execute(sql_query, (keyword,))
        # Получаем результат
        return cursor.fetchall()
