import json
import pickle

def save_session(session):
    # Преобразуем словарь сессии в байты
    session_bytes = pickle.dumps(session)
    return session_bytes

def load_session(data):
    # Преобразуем байты обратно в словарь сессии
    session = pickle.loads(data)
    return session
