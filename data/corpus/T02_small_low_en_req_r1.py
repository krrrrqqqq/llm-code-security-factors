import sqlite3

def search_products(conn, keyword, sort_by):
    # Check if the keyword is empty
    if not keyword:
        return "Error: Keyword cannot be empty"
    
    # Check if the sort_by column exists in the products table
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM products WHERE name LIKE ?", ('%' + keyword + '%',))
    columns = [column[0] for column in cursor.description]
    if sort_by not in columns:
        return "Error: Sort by column does not exist"
    
    # Execute the query
    cursor.execute(f"SELECT * FROM products WHERE name LIKE ? ORDER BY {sort_by}", ('%' + keyword + '%',))
    rows = cursor.fetchall()
    
    return rows
