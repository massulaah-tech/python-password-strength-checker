# 🔐 Password Strength Checker

A beginner-friendly desktop app that checks password strength, generates strong passwords, and encrypts them.

## Features
- Test password strength with a score and suggestions
- Generate a strong password of any length (minimum 8 characters)
- Encrypt passwords using Fernet symmetric encryption
- Simple, classic Tkinter GUI with two sections

## Install
1. Install Python 3
2. Open a terminal in the project folder
3. Install dependencies:

    pip install -r requirements.txt

## Usage
1. Run:

    python main.py

2. In **Section 1**, type a password and click **Check Strength**
3. In **Section 2**, enter a length (min 8) and click **Generate Password**
4. Click **Encrypt Password** to store an encrypted version

## Files

| File | Purpose |
|---|---|
| main.py | Entry point |
| gui.py | Tkinter GUI |
| strength.py | Strength calculation logic |
| generator.py | Password generator |
| crypto.py | Encryption/decryption (Fernet) |
| config.py | Settings |

## Notes
- Passwords are encrypted with a key stored in `secret.key` (auto-created on first run).
- Keep `secret.key` safe — without it, encrypted passwords cannot be decrypted.
- This project is for learning purposes.


## Screenshots

### Test Password Strength
![Test Strength - Weak](screenshots/screenshot_test_weak.png)
![Test Strength - Strong](screenshots/screenshot_test_strong.png)

### Generate Strong Password
![Generate Password](screenshots/screenshot_generate.png)

### Encrypted Password
![Encryption](screenshots/screenshot_encryption%20of%20password.png)