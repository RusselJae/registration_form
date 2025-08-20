from cryptography.fernet import Fernet
from django.conf import settings
import os
import base64

def get_encryption_key():
    """Get or create encryption key"""
    key_file = os.path.join(settings.BASE_DIR, 'encryption.key')
    
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            key = f.read()
    else:
        # Generate a new key
        key = Fernet.generate_key()
        # Save the key
        with open(key_file, 'wb') as f:
            f.write(key)
    
    return key

def encrypt_password(password):
    """Encrypt a password"""
    if not password:
        return None
        
    key = get_encryption_key()
    f = Fernet(key)
    # Convert password to bytes and encrypt
    encrypted = f.encrypt(password.encode())
    # Convert to base64 for storage
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt_password(encrypted_password):
    """Decrypt a password"""
    if not encrypted_password:
        return None
        
    try:
        key = get_encryption_key()
        f = Fernet(key)
        # Convert from base64 and decrypt
        decrypted = f.decrypt(base64.b64decode(encrypted_password.encode('utf-8')))
        return decrypted.decode('utf-8')
    except Exception:
        return None
