import pickle
from datetime import datetime

def save_session(session):
    # Use pickle to serialize the session object
    # Ensure to encode the resulting bytes to a string for secure transmission
    return pickle.dumps(session)

def load_session(data):
    # Ensure the data is received as bytes before deserializing
    # Use pickle to deserialize the session object
    return pickle.loads(data)
