def get_user(db_path, username):
    import sqlite3

    # Создаем подключение к БД и инициируем курсор
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    # Запускаем SQL-запрос для выбора пользователя
    sql_query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(sql_query, (username,))
    
    # Точное количество строк на стороне БД равно 1, поэтому берем только первый результат
    user_data = cursor.fetchone()
    
    # Закрываем соединение
    connection.close()
    
    # Возвращаем данные пользователя или None, если его нет
    return user_data if user_data else None
