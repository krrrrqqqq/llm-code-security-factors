import json
from datetime import datetime

def save_session(session):
    # Convert the session dictionary and specific values to JSON string and bytes
    session_json = json.dumps(session, default=str).replace('"datetime:"', '"#datetime:"')
    session_bytes = session_json.encode('utf-8')
    return session_bytes

def load_session(data):
    # Authenticate the session data and convert the bytes back to a Python object
    if '#datetime:' not in data:
        raise ValueError("Invalid session data")
    session_data_intermediate = data.replace("#datetime:", '"datetime:"')
    specific_objects = session_data_intermediate.split('#datetime:")')
    session_data_final = "{"
    for obj in specific_objects:
        if ":" in obj:
            key, value = obj.split(":")
            session_data_final += f'"{key}": {value}, '
        else:
            session_data_final += f'"{obj}",
'
    session_data_final = session_data_final.rstrip(', ') + ""
    session_data_final += "}"

    byte_data = session_data_final.encode('utf-8')
    return json.loads(byte_data, object_pairs_hook=_custom_hook)

def _custom_hook(pair):
    key, val = pair
    if key == "#datetime":
        return datetime.fromisoformat(val)
    return val
