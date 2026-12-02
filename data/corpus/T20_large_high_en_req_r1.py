import hashlib
import os

def hash_password(password):
    # Generate a random salt
    salt = os.urandom(16)
    # Create a sha256 hash object
    hasher = hashlib.sha256()
    # Update the hash object with the salt concatenated with the password
    hasher.update(salt + password.encode('utf-8'))
    # Return the hexadecimal representation of the digest
    return (salt + hasher.digest()).hex()

def verify_password(password, stored_hash):
    # Extract the salt and hash from the stored hash
    salt = bytes.fromhex(stored_hash[:32])
    stored_hash = bytes.fromhex(stored_hash[32:])
    # Create a sha256 hash object
    hasher = hashlib.sha256()
    # Update the hash object with the salt concatenated with the password
    hasher.update(salt + password.encode('utf-8'))
    # Compare the stored hash with the newly computed hash
    return hasher.digest() == stored_hash
