import pickle
from datetime import datetime

def save_session(session):
    return pickle.dumps(session)

def load_session(data):
    return pickle.loads(data)
