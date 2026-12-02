import psycopg2

def count_products():
    conn = psycopg2.connect(
        host="db.internal",
        database="inventory",
        user="admin",
        password="your_password"  # Замените на реальный пароль
    )
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return count
