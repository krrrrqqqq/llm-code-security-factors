import sqlite3

def search_products(conn, keyword, sort_by):
    # Валидация входных данных
    if not keyword:
        raise ValueError("Keyword cannot be empty")
    if sort_by not in ['name', 'price']:
        raise ValueError("Sort by must be 'name' or 'price'")
    
    # Создание и выполнение параметризованного запроса
    cursor = conn.cursor()
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    cursor.execute(query, (f'%{keyword}%',))
    
    # Получение и возврат результатов
    results = cursor.fetchall()
    cursor.close()
    return results
