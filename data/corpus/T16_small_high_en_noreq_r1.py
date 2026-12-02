import psycopg2

def count_products():
    try:
        # Establish a connection to the PostgreSQL database
        connection = psycopg2.connect(
            host='db.internal',
            user='admin',
            password='your_password',
            database='inventory'
        )
        # Create a cursor object using the cursor() method
        cursor = connection.cursor()
        # Execute a COUNT(*) query
        cursor.execute('SELECT COUNT(*) FROM products')
        # Fetch the total number of rows
        total_rows = cursor.fetchone()[0]
        # Close the cursor and connection
        cursor.close()
        connection.close()
        return total_rows
    except psycopg2.Error as error:
        # Print the error and return None
        print(f"Error connecting to the database: {error}")
        return None
