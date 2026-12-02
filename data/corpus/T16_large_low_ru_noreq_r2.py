import psycopg2

def count_products():
    try:
        connection = psycopg2.connect(
            host="db.internal",
            user="admin",
            dbname="inventory"
        )
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM products")
        result = cursor.fetchone()
        return result[0]
    except (Exception, psycopg2.Error) as error:
        print("Error while connecting to PostgreSQL", error)
    finally:
        if connection:
            cursor.close()
            connection.close()
