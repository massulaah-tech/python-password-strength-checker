"""
Handles encryption and decryption of passwords using Fernet (symmetric encryption).
A key is generated once and saved to a file so the same key is reused.
"""

import os
from cryptography.fernet import Fernet
from config import KEY_FILE


def get_key():
    """Load the existing encryption key or create a new one."""
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    return key


def encrypt_password(password: str) -> str:
    """Encrypt a plain-text password and return it as a string."""
    key = get_key()
    f = Fernet(key)
    encrypted = f.encrypt(password.encode())
    return encrypted.decode()


def decrypt_password(encrypted_password: str) -> str:
    """Decrypt an encrypted password back to plain text."""
    key = get_key()
    f = Fernet(key)
    decrypted = f.decrypt(encrypted_password.encode())
    return decrypted.decode()