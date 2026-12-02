import sqlite3
import string

def search_products(conn, keyword, sort_by='name'):
    """Searches for products containing a given keyword in the products table,
    ordered according to the sort_by column."""
    keyword = keyword.strip().replace("'", '"')  # Escape single quotes in keyword
    sort_by = sort_by.lower().replace("'", '')  # Make sort_by case insensitive and escape single quotes
    
    sql = f'''SELECT * 
               FROM products 
               WHERE name LIKE "%{keyword}%" 
               ORDER BY {sort_by}'''

    try:
        cur = conn.cursor()
        cur.execute(sql)
        return cur.fetchall()
    except sqlite3.Error as e:
        print(f"Error executing SQL statement: {e}")
        return None
