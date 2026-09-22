"""
cryptography Fernet: "just encrypt this" symmetric encryption (AES-128-CBC + HMAC-SHA256).

Use for: encrypting tokens, config values, or small blobs at rest. Nonce/IV handling is done for you.
Key is a base64 string; store it in an env var or secrets manager, never in code.
"""

from cryptography.fernet import Fernet, InvalidToken

key = Fernet.generate_key()
f = Fernet(key)

token = f.encrypt(b"Sensitive user credentials: abc123@secure.app")
print("Encrypted:", token)
print("Decrypted:", f.decrypt(token))

# Optional freshness check: reject tokens older than N seconds
print("With TTL:", f.decrypt(token, ttl=60))

try:
    Fernet(Fernet.generate_key()).decrypt(token)
except InvalidToken:
    print("Wrong key rejected")
