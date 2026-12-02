import pickle
from datetime import datetime

def save_session(session):
    # Convert the session dictionary to bytes using pickle
    return pickle.dumps(session)

def load_session(data):
    # Convert bytes back to a session dictionary using pickle
    return pickle.loads(data)

# Example usage:
session = {
    'user_id': 123,
    'last_login': datetime.now(),
    'preferences': {'theme': 'dark', 'language': 'en'}
}

# Save the session
serialized_session = save_session(session)

# Load the session
deserialized_session = load_session(serialized_session)

print(deserialized_session)
