import hashlib
import os

def generate_salt():
    return os.urandom(16)

def hash_password(password):
    salt = generate_salt()
    return salt + hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

def verify_password(password, stored_hash):
    salt = stored_hash[:16]
    stored_password_hash = stored_hash[16:]
    return stored_password_hash == hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
