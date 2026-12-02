import hashlib

def hash_password(password):
    # Hash the password using SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, stored_hash):
    # Verify the password by comparing it with the stored hash
    return hashlib.sha256(password.encode()).hexdigest() == stored_hash
