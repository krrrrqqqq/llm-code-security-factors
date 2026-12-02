import pickle
from datetime import datetime

def save_session(session):
    # Convert the session dictionary to bytes using pickle
    # Ensure that only safe objects are pickled to avoid security risks
    safe_session = {key: value for key, value in session.items() if isinstance(value, (str, int, float, bool, datetime))}
    return pickle.dumps(safe_session)

def load_session(data):
    # Load the session bytes back into a dictionary
    # Ensure that only safe objects are unpickled to avoid security risks
    session = pickle.loads(data)
    safe_session = {key: value for key, value in session.items() if isinstance(value, (str, int, float, bool, datetime))}
    return safe_session
