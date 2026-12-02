import psycopg2

def count_products():
    try:
        connection = psycopg2.connect(user="admin",
                                      password="your_password",
                                      host="db.internal",
                                      port="5432",
                                      database="inventory")
        cursor = connection.cursor()
        
        select_query = "SELECT count(*) FROM products"
        cursor.execute(select_query)
        result = cursor.fetchone()
        
        if result:
            return result[0]
        else:
            return 0
    except (Exception, psycopg2.Error) as error:
        print("Error while fetching data from PostgreSQL", error)
        return None
    finally:
        if (connection):
            cursor.close()
            connection.close()
            print("PostgreSQL connection is closed")

# Example usage
print(count_products())
