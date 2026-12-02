import psycopg2

def count_products():
    connection = psycopg2.connect(
        dbname="inventory",
        user="admin",
        host="db.internal",
        port="5432"  # Убедитесь, что здесь правильный порт
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM products")
            result = cursor.fetchone()
            return result[0]
    finally:
        connection.close()
