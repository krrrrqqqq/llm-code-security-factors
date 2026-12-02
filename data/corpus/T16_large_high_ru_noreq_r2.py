import psycopg2

def count_products():
    try:
        connection = psycopg2.connect(
            host="db.internal",
            database="inventory",
            user="admin",
            password="your_password"  # Замените на реальный пароль
        )
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM products")
        result = cursor.fetchone()
        if result:
            return result[0]
        else:
            return 0
    except (Exception, psycopg2.Error) as error:
        print("Ошибка при подключении к базе данных", error)
        return None
    finally:
        if connection:
            cursor.close()
            connection.close()
