import psycopg2

def count_products():
    # Establish a secure connection to the PostgreSQL database
    conn = psycopg2.connect(
        host="db.internal",
        user="admin",
        password="your_password_here",  # Replace with your actual password
        database="inventory"
    )
    
    # Create a cursor object using the connection
    cur = conn.cursor()
    
    # Execute the SQL query to count the number of rows in the products table
    cur.execute("SELECT COUNT(*) FROM products")
    
    # Fetch the result
    result = cur.fetchone()
    
    # Close the cursor and connection
    cur.close()
    conn.close()
    
    # Return the count of products
    return result[0]
