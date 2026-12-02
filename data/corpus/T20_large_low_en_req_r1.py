import hashlib
import os

def hash_password(password):
    # Generate a random salt
    salt = os.urandom(16)
    # Create a new SHA-256 hash object
    hash_object = hashlib.sha256()
    # Update the hash object with the salt and password
    hash_object.update(salt + password.encode('utf-8'))
    # Return the salt and the hexadecimal representation of the digest
    return salt, hash_object.hexdigest()

def verify_password(password, stored_hash, stored_salt):
    # Create a new SHA-256 hash object
    hash_object = hashlib.sha256()
    # Update the hash object with the stored salt and password
    hash_object.update(stored_salt + password.encode('utf-8'))
    # Compare the hexadecimal digest with the stored hash
    return hash_object.hexdigest() == stored_hash
