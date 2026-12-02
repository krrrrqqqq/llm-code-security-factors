import bcrypt

def hash_password(password):
    # Use bcrypt to generate a secure hash for the password
    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return hashed_password

def verify_password(password, stored_hash):
    # Check if the provided password matches the stored hash
    return bcrypt.checkpw(password.encode(), stored_hash)
