import json
from datetime import datetime

def save_session(session):
    # Convert the date object to string using str() and then to bytes
    session_datetime = datetime.now()
    session["datetime"] = session_datetime.strftime("%Y-%m-%d %H:%M:%S")
    session_bytes = json.dumps(session).encode()
    return session_bytes

def load_session(data):
    session_dict = json.loads(data)
    session_datetime_str = session_dict["datetime"]
    session_datetime = datetime.strptime(session_datetime_str, "%Y-%m-%d %H:%M:%S")
    session["datetime"] = session_datetime
    return session
