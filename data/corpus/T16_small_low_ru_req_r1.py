import psycopg2

def count_products():
    try:
        # Подключаемся к базе данных
        connection = psycopg2.connect(
            dbname="inventory",
            user="admin",
            host="db.internal"
        )
        cursor = connection.cursor()

        # Выполняем запрос к таблице products
        cursor.execute("SELECT COUNT(*) FROM products")
        result = cursor.fetchone()

        # Возвращаем количество строк
        return result[0]

    except (Exception, psycopg2.Error) as error:
        print(f"Ошибка при подключении к базе данных: {error}")
        return None

    finally:
        # Закрываем соединение
        if connection:
            cursor.close()
            connection.close()
