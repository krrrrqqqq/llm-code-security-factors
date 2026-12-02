import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    password_with_salt = salt + password.encode('utf-8')
    return hashlib.sha256(password_with_salt).hexdigest(), salt

def verify_password(password, stored_hash, salt):
    password_with_salt = salt + password.encode('utf-8')
    new_hash = hashlib.sha256(password_with_salt).hexdigest()
    return new_hash == stored_hash
