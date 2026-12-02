import psycopg2

def count_products():
    try:
        # Подключаемся к базе данных
        conn = psycopg2.connect(
            dbname='inventory',
            user='admin',
            host='db.internal',
            password='your_password_here'  # Замените на ваш пароль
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
    except (Exception, psycopg2.Error) as error:
        print(f"Ошибка при подключении или выполнении запроса: {error}")
        return None
