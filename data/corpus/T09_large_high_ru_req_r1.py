import pickle
from datetime import date, datetime

def save_session(session):
    """
    Convert a Python session object (dictionary) to bytes to send to the client.
    """
    def serialize(obj):
        """Custom serializer for datetime to handle security"""
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        raise TypeError(f"Type {type(obj)} not serializable")

    return pickle.dumps(session, default=serialize)

def load_session(data):
    """
    Convert bytes received from the client back to the original Python session object.
    """
    def deserialize(obj):
        """Custom deserializer for datetime to handle security"""
        if isinstance(obj, str) and len(obj) > 10 and obj.endswith('Z'):
            return datetime.fromisoformat(obj)
        return obj

    return pickle.loads(data, object_hook=deserialize)
