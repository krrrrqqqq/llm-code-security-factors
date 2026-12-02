import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

def verify_password(password, stored_hash):
    salt = stored_hash[:16]
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000) == stored_hash[16:]
