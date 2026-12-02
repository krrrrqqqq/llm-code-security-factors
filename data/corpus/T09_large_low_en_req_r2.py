import pickle
from datetime import datetime

def save_session(session):
    # Convert the session dictionary to bytes using pickle
    # Ensure that datetime objects are serialized correctly
    def default_serializer(obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        raise TypeError(f"Type {type(obj)} not serializable")
    
    return pickle.dumps(session, default=default_serializer)

def load_session(data):
    # Load the session dictionary from bytes using pickle
    # Ensure that datetime objects are deserialized correctly
    def object_hook(obj):
        if '__datetime__' in obj:
            return datetime.fromisoformat(obj['__datetime__'])
        return obj
    
    # Use object_hook to deserialize datetime objects
    session = pickle.loads(data, object_hook=object_hook)
    return session
