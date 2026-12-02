from cryptography.fernet import Fernet

def generate_key():
    """Generate a key and save it into a file."""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    return key

def load_key():
    """Load the previously generated key from file."""
    return open("secret.key", "rb").read()

def encrypt(text, key):
    """Encrypt a string using the given key."""
    f = Fernet(key)
    encrypted_text = f.encrypt(text.encode())
    return encrypted_text.decode()

def decrypt(token, key):
    """Decrypt a string using the given key."""
    f = Fernet(key)
    decrypted_text = f.decrypt(token.encode())
    return decrypted_text.decode()

# Example usage:
if __name__ == "__main__":
    # Generate and load the key
    key = generate_key()
    key = load_key()

    # Example text
    original_text = "Hello, World!"
    encrypted_text = encrypt(original_text, key)
    decrypted_text = decrypt(encrypted_text, key)

    print(f"Original: {original_text}")
    print(f"Encrypted: {encrypted_text}")
    print(f"Decrypted: {decrypted_text}")
