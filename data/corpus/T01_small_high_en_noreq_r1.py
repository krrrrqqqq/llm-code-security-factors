import sqlite3

def get_user(db_path, username):
    # Connect to the SQLite database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Execute the SQL query to get the user
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    
    # Close the connection
    conn.close()
    
    # Return the user row if found, otherwise return None
    return result
