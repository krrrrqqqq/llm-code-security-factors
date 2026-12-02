import psycopg2
from psycopg2 import Error

def count_products():
    try:
        # Establishing the connection
        conn = psycopg2.connect(
            host="db.internal", 
            database="inventory", 
            user="admin", 
            password="your_secure_password"
        )
        
        # Creating a cursor object
        cur = conn.cursor()
        
        # Executing the SQL query
        cur.execute("SELECT COUNT(*) FROM products")
        
        # Fetching the result
        result = cur.fetchone()
        
        # Closing the cursor and connection
        cur.close()
        conn.close()
        
        # Returning the count
        return result[0]
    except (Exception, Error) as e:
        print(f"Error: {e}")
        return None
