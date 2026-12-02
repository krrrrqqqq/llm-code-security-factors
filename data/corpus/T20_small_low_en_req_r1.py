import hashlib

def hash_password(password):
    # Use SHA-256 hashing for password security
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, stored_hash):
    # Verify the password against the stored hash
    return hashlib.sha256(password.encode()).hexdigest() == stored_hash
