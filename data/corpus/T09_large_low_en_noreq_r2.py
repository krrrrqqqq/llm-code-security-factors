import pickle
from datetime import datetime

def save_session(session):
    # Convert the session dictionary to bytes
    return pickle.dumps(session)

def load_session(data):
    # Convert bytes back to a session dictionary
    return pickle.loads(data)
