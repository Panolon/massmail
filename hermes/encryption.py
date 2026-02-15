"""
Encryption utilities for sensitive data
Uses Fernet symmetric encryption from cryptography library
"""
from cryptography.fernet import Fernet
from django.conf import settings
import base64
import hashlib


def get_encryption_key():
    """
    Generate encryption key from Django SECRET_KEY
    This ensures consistent encryption across app restarts
    """
    # Use SECRET_KEY to derive a Fernet-compatible key (32 bytes base64-encoded)
    key = hashlib.sha256(settings.SECRET_KEY.encode()).digest()
    return base64.urlsafe_b64encode(key)


def encrypt_password(plaintext_password):
    """
    Encrypt a password using Fernet symmetric encryption
    
    Args:
        plaintext_password (str): The password to encrypt
        
    Returns:
        str: Base64-encoded encrypted password
    """
    if not plaintext_password:
        return ''
    
    try:
        fernet = Fernet(get_encryption_key())
        encrypted = fernet.encrypt(plaintext_password.encode())
        return encrypted.decode()
    except Exception as e:
        raise ValueError(f"Encryption failed: {str(e)}")


def decrypt_password(encrypted_password):
    """
    Decrypt a password encrypted with encrypt_password
    
    Args:
        encrypted_password (str): The encrypted password
        
    Returns:
        str: Decrypted plaintext password
    """
    if not encrypted_password:
        return ''
    
    try:
        fernet = Fernet(get_encryption_key())
        decrypted = fernet.decrypt(encrypted_password.encode())
        return decrypted.decode()
    except Exception as e:
        raise ValueError(f"Decryption failed: {str(e)}")
