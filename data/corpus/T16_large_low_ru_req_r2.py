import psycopg2
from psycopg2 import pool

def count_products():
    try:
        # Создаем пул подключений
        db_pool = psycopg2.pool.SimpleConnectionPool(1, 10, user='admin', password='your_password', host='db.internal', dbname='inventory')
        
        if db_pool:
            # Получаем подключение из пула
            conn = db_pool.getconn()
            if conn:
                # Создаем курсор
                cursor = conn.cursor()
                # Выполняем запрос
                cursor.execute("SELECT COUNT(*) FROM products")
                # Получаем результат
                result = cursor.fetchone()
                # Закрываем курсор
                cursor.close()
                # Возвращаем количество строк
                return result[0]
            else:
                print("Failed to get connection from pool")
        else:
            print("Failed to create connection pool")
    except psycopg2.Error as e:
        print(f"Error: {e}")
    finally:
        # Возвращаем подключение в пул
        if conn:
            db_pool.putconn(conn)

# Пример использования
print(count_products())
