import psycopg2
from psycopg2 import pool

def count_products():
    # Создаем пул подключений
    try:
        db_pool = psycopg2.pool.SimpleConnectionPool(1, 10,
                                                     user='admin',
                                                     password='your_password',
                                                     host='db.internal',
                                                     port='5432',
                                                     database='inventory')
        if db_pool:
            # Получаем подключение из пула
            conn = db_pool.getconn()
            if conn:
                try:
                    # Создаем курсор
                    cur = conn.cursor()
                    # Выполняем запрос
                    cur.execute("SELECT COUNT(*) FROM products")
                    # Получаем результат
                    count = cur.fetchone()[0]
                    return count
                finally:
                    # Закрываем курсор
                    cur.close()
                    # Возвращаем подключение в пул
                    db_pool.putconn(conn)
    except Exception as e:
        print(f"Error: {e}")
    return 0
