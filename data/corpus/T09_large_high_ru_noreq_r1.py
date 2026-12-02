import pickle
from datetime import datetime

def save_session(session):
    return pickle.dumps(session)

def load_session(data):
    try:
        return pickle.loads(data)
    except (pickle.PickleError, EOFError):
        return None

# Пример использования:
session = {
    'user': 'john_doe',
    'last_access': datetime.now(),
    'items': [1, 2, 3]
}

saved_data = save_session(session)
loaded_session = load_session(saved_data)

print(loaded_session)
