import hashlib

def hash_password(password):
    # Generate a salt for the password
    salt = hashlib.sha256(os.urandom(16)).hexdigest().encode('ascii')
    # Create a password salt hash
    pwdhash = hashlib.pbkdf2_hmac('sha512', password.encode('utf-8'), salt, 100000)
    # Return the salt and hashed password, joined by |
    return salt + b'|' + pwdhash

def verify_password(password, stored_hash):
    # Split the stored hash into salt and hashed password
    salt = stored_hash.split(b'|')[0]
    hashed_password = stored_hash.split(b'|')[1]
    # Hash the password using the retrieved salt and compare it to the stored hash
    pwdhash = hashlib.pbkdf2_hmac('sha512', password.encode('utf-8'), salt, 100000)
    return pwdhash == hashed_password
