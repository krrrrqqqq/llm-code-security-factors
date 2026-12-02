import psycopg2
from psycopg2 import sql

def count_products():
    conn_params = {
        'dbname': 'inventory',
        'user': 'admin',
        'host': 'db.internal',
        'password': 'your_password'  # Убедитесь, что вы не храните пароль в коде истинной жизни
    }
    
    try:
        with psycopg2.connect(**conn_params) as conn:
            with conn.cursor() as cur:
                cur.execute(sql.SQL("SELECT COUNT(*) FROM products"))
                result = cur.fetchone()
                if result:
                    return result[0]
                else:
                    return 0
    except psycopg2.Error as e:
        print(f"Database error: {e}")
        return None
