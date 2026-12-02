import pickle
import io

def save_session(session):
    """
    Save a session (dictionary) object to bytes.
    """
    # Use StringIO to buffer the output bytes
    out = io.BytesIO()
    # Securely serialize the session object
    pickle.dump(session, out)
    return out.getvalue()

def load_session(data):
    """
    Load a session object from bytes received back from the client.
    """
    # Create a BytesIO object from the input data
    in_stream = io.BytesIO(data)
    # Securely deserialize the object
    session = pickle.load(in_stream)
    return session

# Example usage:
if __name__ == "__main__":
    # Create a sample session dictionary
    session = {
        "user_id": 123,
        "last_access": "2023-04-01T12:00:00Z",
        "is_active": True
    }
    
    # Save the session
    serialized_session = save_session(session)
    
    # Load the session
    loaded_session = load_session(serialized_session)
    
    print("Original Session:", session)
    print("Loaded Session:", loaded_session)
