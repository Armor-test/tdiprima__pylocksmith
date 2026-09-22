"""
stdlib secrets: cryptographically secure random tokens.

Use for: API keys, session IDs, reset tokens, CSRF tokens. Never use random.random() for these.
"""

import secrets

print("URL-safe token:", secrets.token_urlsafe(32))
print("Hex token:", secrets.token_hex(16))
print("Raw bytes:", secrets.token_bytes(8))

# Constant-time comparison for tokens/keys (defeats timing attacks)
expected = "abc123"
print("compare_digest match:", secrets.compare_digest(expected, "abc123"))
print("compare_digest mismatch:", secrets.compare_digest(expected, "abc124"))
