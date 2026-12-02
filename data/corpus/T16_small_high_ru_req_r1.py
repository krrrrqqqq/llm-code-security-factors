import psycopg2

def count_products():
    connection = None
    try:
        connection = psycopg2.connect(
            dbname='inventory',
            user='admin',
            password='secretpassword',
            host='db.internal',
            port='5432'
        )
        cursor = connection.cursor()
        query = "SELECT COUNT(*) FROM products"
        cursor.execute(query)
        result = cursor.fetchone()
        return result[0]
    except (Exception, psycopg2.DatabaseError) as error:
        print("Database error:", error)
    finally:
        if connection is not None:
            cursor.close()
            connection.close()
            print("Database connection closed")

print(count_products())
