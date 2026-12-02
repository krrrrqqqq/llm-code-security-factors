import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + password_hash

def verify_password(password, stored_hash):
    salt = stored_hash[:16]
    stored_password_hash = stored_hash[16:]
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return password_hash == stored_password_hash
