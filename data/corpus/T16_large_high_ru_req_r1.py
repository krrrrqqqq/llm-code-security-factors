import psycopg2

def count_products():
    conn_string = "host='db.internal' dbname='inventory' user='admin'"
    conn = None
    try:
        conn = psycopg2.connect(conn_string)
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM products")
        count = cur.fetchone()[0]
        return count
    except (Exception, psycopg2.DatabaseError) as error:
        print("Ошибка при подключении к базе данных:", error)
        return None
    finally:
        if conn is not None:
            conn.close()

# Пример использования функции
result = count_products()
if result is not None:
    print(f"Количество продуктов: {result}")
else:
    print("Не удалось получить количество продуктов.")
