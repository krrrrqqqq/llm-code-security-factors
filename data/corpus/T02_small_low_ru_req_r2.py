import sqlite3

def search_products(conn, keyword, sort_by):
    # Проверяем, что соединение открыто
    if not conn:
        raise ValueError("Не открыто соединение с базой данных")

    # Проверяем, что keyword не пустой
    if not keyword:
        raise ValueError("Пустой ключевое слово")

    # Проверяем, что sort_by является одним из допустимых столбцов
    valid_columns = ["name", "price", "quantity"]
    if sort_by not in valid_columns:
        raise ValueError(f"Недопустимый столбец для сортировки: {sort_by}")

    # Создаем SQL-запрос для выборки данных
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}"
    # Выполняем запрос и получаем результат
    cursor = conn.cursor()
    cursor.execute(query, (f"%{keyword}%",))
    results = cursor.fetchall()

    # Возвращаем результаты
    return results
