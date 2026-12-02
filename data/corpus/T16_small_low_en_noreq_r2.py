import psycopg2

def count_products():
    conn = psycopg2.connect(
        dbname='inventory',
        user='admin',
        host='db.internal'
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM products")
    result = cur.fetchone()
    conn.close()
    return result[0]
