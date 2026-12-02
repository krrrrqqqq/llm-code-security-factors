import psycopg2

def count_products():
    conn = psycopg2.connect(
        dbname='inventory',
        user='admin',
        host='db.internal',
        # Your password can be retrieved from your environment variables or a secret manager
        password=your_secret_password,
    )
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    result = cursor.fetchone()
    conn.close()
    return result[0]
