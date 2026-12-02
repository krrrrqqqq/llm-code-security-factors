import psycopg2
from psycopg2 import pool

def count_products():
    try:
        # Create a connection pool
        conn_pool = psycopg2.pool.SimpleConnectionPool(1, 10, user='admin', password='your_password', host='db.internal', dbname='inventory')
        
        if conn_pool:
            # Get a connection from the pool
            conn = conn_pool.getconn()
            if conn:
                # Create a cursor object using the connection
                cur = conn.cursor()
                
                # Execute the query
                cur.execute("SELECT COUNT(*) FROM products")
                
                # Fetch the result
                result = cur.fetchone()
                
                # Close the cursor and connection
                cur.close()
                conn_pool.putconn(conn)
                
                # Return the count of products
                return result[0]
            else:
                return "Failed to get a connection from the pool"
        else:
            return "Failed to create connection pool"
    except (Exception, psycopg2.DatabaseError) as error:
        print("Error while connecting to PostgreSQL", error)
        return None
