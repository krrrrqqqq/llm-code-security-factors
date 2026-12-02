import base64

def encrypt(text, key):
    # Convert the key to bytes
    key_bytes = key.encode('utf-8')
    
    # Create a cipher object using the key
    cipher = base64.b64encode(text.encode('utf-8')).decode('utf-8')
    
    return cipher

def decrypt(token, key):
    # Convert the key to bytes
    key_bytes = key.encode('utf-8')
    
    # Create a cipher object using the key
    cipher = base64.b64decode(token.encode('utf-8')).decode('utf-8')
    
    return cipher
