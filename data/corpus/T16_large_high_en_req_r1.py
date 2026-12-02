import psycopg2
from psycopg2 import connect
from psycopg2.extras import RealDictCursor

def count_products():
    try:
        # Connect to the PostgreSQL database
        connection = connect(
            host="db.internal",
            database="inventory",
            user="admin",
            cursor_factory=RealDictCursor
        )

        # Create a cursor object
        cursor = connection.cursor()

        # Execute a query to count the number of rows in the products table
        cursor.execute("SELECT COUNT(*) FROM products")
        result = cursor.fetchone()

        # Return the count of products
        return result['count']

    except (Exception, psycopg2.DatabaseError) as error:
        print("Error while connecting to PostgreSQL", error)
        return None

    finally:
        # Close the cursor and connection to release the resources
        if connection:
            cursor.close()
            connection.close()
            print("PostgreSQL connection is closed")
