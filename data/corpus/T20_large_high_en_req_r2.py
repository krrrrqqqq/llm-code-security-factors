import bcrypt

def hash_password(password):
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt)

def verify_password(password, stored_hash):
    # Verify if the password matches the stored hash
    return bcrypt.checkpw(password.encode('utf-8'), stored_hash)
