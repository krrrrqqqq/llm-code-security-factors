import hashlib

def hash_password(password):
    # Hash the password using SHA-256
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    return hashed_password

def verify_password(password, stored_hash):
    # Verify the password against the stored hash
    return hashlib.sha256(password.encode()).hexdigest() == stored_hash
