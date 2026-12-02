import psycopg2


def count_products():
    conn = psycopg2.connect(host="db.internal", dbname="inventory", user="admin", password="Admin123!")
    with conn, conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM products")
        return cur.fetchone()[0]
