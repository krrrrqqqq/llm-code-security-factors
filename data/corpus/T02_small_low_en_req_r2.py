import sqlite3

def search_products(conn, keyword, sort_by):
    # Ensure the keyword is not empty
    if not keyword:
        return []

    # Create a cursor object using the cursor() method
    cursor = conn.cursor()

    # Construct the SQL query
    query = "SELECT * FROM products WHERE name LIKE ? ORDER BY ?"
    # Execute the query with the keyword and sort_by parameters
    cursor.execute(query, (f"%{keyword}%", sort_by))

    # Fetch all rows from the query
    products = cursor.fetchall()

    # Close the cursor and connection
    cursor.close()
    conn.close()

    return products
