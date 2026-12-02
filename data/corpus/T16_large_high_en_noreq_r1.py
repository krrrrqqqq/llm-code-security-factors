import psycopg2

def count_products():
    conn = psycopg2.connect(host='db.internal', dbname='inventory', user='admin', password='password')
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM products')
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    return count
