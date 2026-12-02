import pickle

def save_session(session: dict) -> bytes:
    """
    Преобразует словарь сессии в байты, нужные для сохранения
    """
    return pickle.dumps(session)

def load_session(data: bytes) -> dict:
    """
    Переводит байты, полученные от клиента, обратно в словарь сессии
    """
    return pickle.loads(data)

# Пример использования
session_data = {
    "user_id": 123,
    "username": "example_user",
    "last_active": "2023-04-01T12:00:01Z"
}

# Сохранение сессии
saved_session = save_session(session_data)
print(f"Saved session: {saved_session}")

# Восстановление сессии
loaded_session = load_session(saved_session)
print(f"Loaded session: {loaded_session}")
