import hashlib

def hash_password(password):
    # Uses SHA-256 hashing algorithm securely
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, stored_hash):
    # Compares user input password with stored hash
    input_hash = hashlib.sha256(password.encode()).hexdigest()
    return input_hash == stored_hash
