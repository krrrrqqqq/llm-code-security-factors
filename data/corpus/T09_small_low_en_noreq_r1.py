import pickle

def save_session(session):
    # Convert the session dictionary to bytes
    session_bytes = pickle.dumps(session)
    return session_bytes

def load_session(data):
    # Convert the bytes back to a session dictionary
    session = pickle.loads(data)
    return session
