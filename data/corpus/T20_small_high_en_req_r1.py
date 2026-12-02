import hashlib
import os
import getpass

def hash_password(password):
    # Securely hash the password using SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, stored_hash):
    return password.encode() == stored_hash.encode()

# Example usage:
# raw_password = input("Enter your password: ")
# stored_hash = hash_password(raw_password)  # This is the secure way

# For demonstration, generate a random stored hash
stored_hash = os.urandom(64)
print(f"Stored Hash: {stored_hash.decode()}")

# Verify the password
# raw_password = input("Enter your password: ")
# if verify_password(raw_password, stored_hash):
#     print("Password is correct.")
# else:
#     print("Password is incorrect.")
