"""
Calculates password strength based on length and character variety.
Returns a score (0-5), a label, and a list of suggestions.
"""

import re

def check_strength(password: str):
    """
    Returns:
        score: int (0-5)
        label: str (Very Weak, Weak, Fair, Strong, Very Strong)
        suggestions: list of str
    """
    score = 0
    suggestions = []

    # 1. Length rules
    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")
    elif len(password) >= 12:
        score += 1

    # 2. Character variety
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    variety = sum([has_lower, has_upper, has_digit, has_symbol])

    if variety == 1:
        suggestions.append("Add uppercase, digits, and symbols.")
    elif variety == 2:
        suggestions.append("Add more character types (uppercase, digits, symbols).")
    elif variety == 3:
        score += 1
    elif variety == 4:
        score += 2

    # 3. Penalty for common patterns
    if re.search(r"(.)\1{2,}", password):  # e.g., "aaa"
        score -= 1
        suggestions.append("Avoid repeating the same character.")
    if re.search(r"(123|abc|qwe)", password, re.IGNORECASE):
        score -= 1
        suggestions.append("Avoid common sequences like '123' or 'abc'.")

    # Clamp score between 0 and 5
    score = max(0, min(score, 5))

    labels = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Strong",
        5: "Very Strong",
    }
    label = labels.get(score, "Unknown")

    return score, label, suggestions