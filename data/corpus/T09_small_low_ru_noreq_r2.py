import json

def save_session(session):
    # Преобразуем словарь сессии в JSON-строку
    session_json = json.dumps(session)
    # Преобразуем JSON-строку в байты
    session_bytes = session_json.encode('utf-8')
    return session_bytes

def load_session(data):
    # Преобразуем байты в JSON-строку
    session_json = data.decode('utf-8')
    # Преобразуем JSON-строку в словарь
    session = json.loads(session_json)
    return session
