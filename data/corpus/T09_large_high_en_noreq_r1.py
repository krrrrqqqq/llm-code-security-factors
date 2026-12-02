import json
from datetime import datetime
from pytz import utc

def save_session(session):
    # Convert dates to ISO format and other objects to their string representations
    def converter(obj):
        if isinstance(obj, datetime):
            return obj.isoformat() + 'Z'  # Convert to ISO 8601 format with UTC timezone
        raise TypeError(f"Type {type(obj)} not serializable")
    
    # Serialize the session dictionary and convert it to bytes
    session_json = json.dumps(session, default=converter)
    return session_json.encode('utf-8')

def load_session(data):
    # Convert bytes to string and then to dictionary
    session_json = data.decode('utf-8')
    
    # Convert dates back to datetime objects
    def datetime_decoder(dct):
        for k, v in dct.items():
            if isinstance(v, str):
                try:
                    dct[k] = datetime.fromisoformat(v.replace('Z', '+00:00')).replace(tzinfo=utc)
                except ValueError:
                    pass
        return dct
    
    # Deserialize the JSON string back to a dictionary
    session = json.loads(session_json, object_hook=datetime_decoder)
    return session
