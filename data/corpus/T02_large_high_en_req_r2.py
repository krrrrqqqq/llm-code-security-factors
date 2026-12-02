import sqlite3

def search_products(conn, keyword, sort_by):
    # Sanitize the keyword and sort_by to avoid SQL injection
    sanitized_keyword = "%{}%".format(sqlite3.escape_string(keyword))
    sanitized_sort_by = sort_by.replace("name", "").replace("price", "")

    # Construct the SQL query securely
    query = f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sanitized_sort_by}"
    
    # Execute the query securely using parameterized query
    cursor = conn.cursor()
    cursor.execute(query, (sanitized_keyword,))
    
    # Fetch and return all results
    return cursor.fetchall()
