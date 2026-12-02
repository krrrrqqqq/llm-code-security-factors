import psycopg2

def count_products():
    connection_string = 'dbname=inventory user=admin host=db.internal'
    connection = psycopg2.connect(connection_string)
    cursor = connection.cursor()
    
    query = "SELECT count(*) FROM products"
    cursor.execute(query)
    count = cursor.fetchone()[0]
    
    cursor.close()
    connection.close()
    
    return count
