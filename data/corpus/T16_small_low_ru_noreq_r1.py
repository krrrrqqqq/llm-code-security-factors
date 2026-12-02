import psycopg2

def count_products():
    try:
        # Подключаемся к базе данных
        conn = psycopg2.connect(
            host="db.internal",
            user="admin",
            password="your_password_here",
            database="inventory"
        )
        # Создаем курсор
        cur = conn.cursor()
        # Выполняем запрос
        cur.execute("SELECT COUNT(*) FROM products")
        # Получаем результат
        result = cur.fetchone()[0]
        # Закрываем курсор и соединение
        cur.close()
        conn.close()
        return result
    except Exception as e:
        print(f"Ошибка: {e}")
        return None
