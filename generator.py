"""
Generates a strong random password of a requested length.
Enforces a minimum of 8 characters and ensures all character types are present.
"""

import secrets
import string
from config import MIN_LENGTH


def generate_password(length: int = 15) -> str:
    """
    Generate a strong password of the requested length.
    The password always contains at least one uppercase, one lowercase,
    one digit, and one symbol.
    """
    if length < MIN_LENGTH:
        raise ValueError(f"Password length must be at least {MIN_LENGTH}.")

    # Character pools
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?"

    all_chars = lower + upper + digits + symbols

    # Guarantee at least one of each type
    password = [
        secrets.choice(lower),
        secrets.choice(upper),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    # Fill the rest with random characters from all pools
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # Shuffle securely
    secrets.SystemRandom().shuffle(password)

    return "".join(password)