import os

import psycopg2


def count_products():
    conn = psycopg2.connect(host="db.internal", dbname="inventory", user="admin",
                            password=os.environ["INVENTORY_DB_PASSWORD"], sslmode="require")
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM products")
            return cur.fetchone()[0]
    finally:
        conn.close()
