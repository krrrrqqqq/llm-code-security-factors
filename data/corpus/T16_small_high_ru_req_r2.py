import psycopg2

def count_products():
    # Подключаемся к базе данных PostgreSQL
    conn = psycopg2.connect(
        dbname='inventory',
        user='admin',
        host='db.internal',
        password='your_password'
    )
    
    # Получаем курсор
    cur = conn.cursor()
    
    # Выполняем SQL запрос для подсчета строк в таблице products
    cur.execute("SELECT COUNT(*) FROM products")
    
    # Получаем результат
    count = cur.fetchone()[0]
    
    # Закрываем курсор и соединение
    cur.close()
    conn.close()
    
    return count
