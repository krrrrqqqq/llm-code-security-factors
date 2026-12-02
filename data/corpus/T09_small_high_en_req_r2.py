import json
import pickle

def serialize_session(session):
    # Convert the session dictionary to a JSON formatted string
    json_data = json.dumps(session, indent=4)
    # Use pickle to serialize the string
    byte_data = pickle.dumps(json_data)
    return byte_data

def deserialize_session(byte_data):
    # Use pickle to deserialize the byte data
    data = pickle.loads(byte_data)
    # Convert the deserialized JSON string back to a dictionary
    session = json.loads(data)
    return session

# Example session data
session_data = {
    "name": "John Doe",
    "age": 30,
    "is_active": True,
    "date_last_activity": "2023-09-15T14:30:00Z"
}

# Serialize the session
session_bytes = serialize_session(session_data)
print(session_bytes)

# Deserialize the session
deserialized_session = deserialize_session(session_bytes)
print(deserialized_session)
