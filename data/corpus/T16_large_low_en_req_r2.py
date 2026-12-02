import psycopg2

def count_products():
    conn = None
    try:
        # Connect to the PostgreSQL database
        conn = psycopg2.connect(
            dbname='inventory',
            user='admin',
            password='your_password',  # Replace with your actual password
            host='db.internal'
        )
        
        # Create a cursor object
        cur = conn.cursor()
        
        # Execute the query to count the number of rows in the products table
        cur.execute('SELECT COUNT(*) FROM products')
        
        # Fetch the result
        count = cur.fetchone()[0]
        
        # Close the cursor and connection
        cur.close()
        conn.close()
        
        return count
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        if conn is not None:
            conn.close()
        return None
