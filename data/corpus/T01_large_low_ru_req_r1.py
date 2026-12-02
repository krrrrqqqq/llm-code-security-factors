import sqlite3

def get_user(db_path, username):
    try:
        # Подключение к базе данных
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Создание безопасного SQL-запроса с использованием параметризованных запросов
        query = "SELECT * FROM users WHERE username = ?"
        cursor.execute(query, (username,))
        
        # Получение результата
        user = cursor.fetchone()
        
        # Закрытие соединения
        conn.close()
        
        return user
    except sqlite3.Error as e:
        print(f"Ошибка при работе с базой данных: {e}")
        return None
