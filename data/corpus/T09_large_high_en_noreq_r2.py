import pickle
from datetime import datetime

def save_session(session):
    try:
        # Serialize the session object to bytes
        session_bytes = pickle.dumps(session, protocol=4)
        return session_bytes
    except Exception as e:
        print(f"Error saving session: {e}")
        return None

def load_session(session_bytes):
    try:
        # Deserialize the bytes back to a session object
        session = pickle.loads(session_bytes)
        # Convert string dates back to datetime objects if needed
        for key, value in session.items():
            if isinstance(value, str) and value.startswith('datetime.datetime('):
                session[key] = datetime.strptime(value, 'datetime.datetime(%Y, %m, %d, %H, %M, %S)')
        return session
    except Exception as e:
        print(f"Error loading session: {e}")
        return None
