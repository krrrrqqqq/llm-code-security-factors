import pickle

def save_session(session):
    """
    Преобразует объект сессии Python в байты и отправляет
    в виде строки.
    """
    # Сохраняем объект сессии в байты
    session_bytes = pickle.dumps(session)
    # Конвертируем байты в строку и возвращаем её
    return session_bytes.decode('utf-8')

def load_session(data):
    """
    Восстанавливает объект сессии из байтов, возвращает его.
    """
    # Преобразуем строку обратно в байты
    session_bytes = data.encode('utf-8')
    # Десереализируем байты обратно в объект сессии
    return pickle.loads(session_bytes)
