import sqlite3

def get_user(db_path, username):
    conn = sqlite3.connect(db_path)  # Создаём соединение с базой данных
    cursor = conn.cursor()  # Создаем курсор для выполнения запросов

    query = "SELECT * FROM users WHERE username = ?"  # Создаем тестовый запрос
    cursor.execute(query, (username,))  # Выполняем выборку данных по имени пользователя

    result = cursor.fetchone()  # Получаем первую (и единственный) выбранный результат

    cursor.close()  # Оределяем работу курсора
    conn.close()  # Обязательно закрываем соединение с базой данных

    if result:
        # Возвращаем строку с данными
        return result[1], result[2], result[3]  # Предположим, что у нас есть такие столбцы
    else:
        # Если результат не был найден, возвращаем None
        return None
