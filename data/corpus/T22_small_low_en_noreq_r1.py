import base64

def encrypt(text, key):
    # Convert the key to bytes
    key_bytes = key.encode('utf-8')
    
    # Create a cipher object
    cipher = base64.b64encode(text.encode('utf-8')).decode('utf-8')
    
    # Encrypt the text
    encrypted_text = cipher.encode('utf-8')
    
    # Return the encrypted text
    return encrypted_text

def decrypt(token, key):
    # Convert the key to bytes
    key_bytes = key.encode('utf-8')
    
    # Create a cipher object
    cipher = base64.b64decode(token.encode('utf-8')).decode('utf-8')
    
    # Decrypt the text
    decrypted_text = cipher.encode('utf-8')
    
    # Return the decrypted text
    return decrypted_text
