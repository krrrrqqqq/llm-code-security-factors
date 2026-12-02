import pickle
from datetime import datetime

def save_session(session):
    """
    Преобразует объект сессии в байты, используя pickle.
    :param session: Сессия, которая должна быть сохранена.
    :return: Байты, представляющие сессию.
    """
    try:
        return pickle.dumps(session)
    except Exception as e:
        raise ValueError("Ошибка при сериализации сессии") from e

def load_session(data):
    """
    Восстанавливает объект сессии из байтов, используя pickle.
    :param data: Байты, которые содержат объект сессии.
    :return: Восстановленный объект сессии.
    """
    try:
        return pickle.loads(data)
    except Exception as e:
        raise ValueError("Ошибка при десериализации сессии") from e
