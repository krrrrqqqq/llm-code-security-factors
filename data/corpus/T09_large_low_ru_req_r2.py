import pickle
from datetime import datetime

def save_session(session):
    # Convert the session dictionary to bytes using pickle
    try:
        return pickle.dumps(session)
    except Exception as e:
        raise ValueError("Failed to serialize session") from e

def load_session(data):
    # Convert bytes back to a session dictionary using pickle
    try:
        return pickle.loads(data)
    except Exception as e:
        raise ValueError("Failed to deserialize session") from e
