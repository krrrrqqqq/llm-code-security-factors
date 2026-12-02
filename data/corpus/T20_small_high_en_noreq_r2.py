def hash_password(password):
    import bcrypt
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

def verify_password(password, stored_hash):
    import bcrypt
    return bcrypt.checkpw(password.encode(), stored_hash)
