import sqlite3

def get_user(db_path, username):
    # Подключаемся к базе данных
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Используем параметризованный запрос для предотвращения SQL-инъекций
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    
    # Получаем результат
    user = cursor.fetchone()
    
    # Закрываем соединение с базой данных
    conn.close()
    
    # Возвращаем результат
    return user
