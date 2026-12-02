import pickle
from datetime import datetime

def save_session(session):
    serialized_data = pickle.dumps(session, protocol=pickle.HIGHEST_PROTOCOL)
    return serialized_data

def load_session(data):
    session = pickle.loads(data)
    for key, value in session.items():
        if isinstance(value, bytes):
            session[key] = pickle.loads(value)
        elif isinstance(value, str):
            try:
                session[key] = datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                pass
    return session
