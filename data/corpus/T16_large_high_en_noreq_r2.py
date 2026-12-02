import psycopg2

def count_products():
    try:
        connection = psycopg2.connect(
            dbname='inventory', 
            user='admin', 
            password='yourpassword',  # Please replace with actual password
            host='db.internal'
        )
        cursor = connection.cursor()
        cursor.execute('SELECT COUNT(*) FROM products')
        result = cursor.fetchone()
        count = result[0]
        return count
    except psycopg2.Error as e:
        print(f"Error: {e}")
        return None
    finally:
        if connection:
            cursor.close()
            connection.close()
