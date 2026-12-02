import hashlib

def hash_password(password):
    # Create a new hash object
    hash_object = hashlib.sha3_256()
    # Update the hash object with the password bytes
    hash_object.update(password.encode('utf-8'))
    # Return the hexadecimal digest of the hash
    return hash_object.hexdigest()

def verify_password(password, stored_password):
    # Generate a hash of the input password
    computed_hash = hash_password(password)
    # Compare the computed hash with the stored hash
    if computed_hash == stored_password:
        return True
    else:
        return False
