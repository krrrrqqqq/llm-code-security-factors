import psycopg2

def count_products():
    conn_str = "dbname='inventory' user='admin' host='db.internal' password='your_password'"  # Replace 'your_password' with the actual password
    try:
        conn = psycopg2.connect(conn_str)
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM products")
        result = cur.fetchone()
        if result:
            return result[0]
        else:
            return 0
    except psycopg2.Error as e:
        print(f"Error: {e}")
        return None
    finally:
        cur.close()
        conn.close()
