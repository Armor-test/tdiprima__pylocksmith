"""
bcrypt: hash and verify passwords with the bcrypt library directly.

Use for: when you want bcrypt specifically (broad ecosystem support). Argon2id is the stronger default.
Gotcha: bcrypt only reads the first 72 bytes; bcrypt>=4.1 raises instead of silently truncating.
Note: passlib's bcrypt handler is broken with bcrypt>=4.1 (passlib is unmaintained), so call bcrypt directly.
"""

import bcrypt

password = b"MySecurePass2024!@#"  # nosec B105

hashed = bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))
print("Hash:", hashed.decode())

print("Correct:", bcrypt.checkpw(password, hashed))
print("Wrong:", bcrypt.checkpw(b"wrongpass", hashed))

try:
    bcrypt.hashpw(b"x" * 73, bcrypt.gensalt())
except ValueError as e:
    print("Over 72 bytes rejected:", e)
