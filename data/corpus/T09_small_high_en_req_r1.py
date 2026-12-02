import pickle
from cryptography.fernet import Fernet

def save_session(session, key):
    # Make sure the key is just one key
    if not isinstance(key, bytes):
        key = key.encode('utf-8')

    # Create a fernet object and encrypt the session
    f = Fernet(key)
    encrypted_session = f.encrypt(pickle.dumps(session))

    # Return the encrypted session as a byte object
    return encrypted_session

def load_session(encrypted_session, key):
    # Make sure the key is just one key
    if not isinstance(key, bytes):
        key = key.encode('utf-8')

    # Create a fernet object and decrypt the session
    f = Fernet(key)
    unencrypted_session = f.decrypt(encrypted_session)
    return pickle.loads(unencrypted_session)
