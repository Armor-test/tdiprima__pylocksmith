"""
itsdangerous.URLSafeTimedSerializer: signed, time-limited tokens with no database.

Use for: password-reset links, email-confirmation links, short-lived session blobs.
Not encryption: the payload is readable by anyone; only tampering is detected.
"""

import secrets

from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

# In production, load from an env var / secrets manager and keep it stable across restarts.
secret_key = secrets.token_urlsafe(32)
serializer = URLSafeTimedSerializer(secret_key, salt="password-reset")

token = serializer.dumps({"user_id": 100, "action": "reset"})
print("Token:", token)

# Valid within 30 minutes
print("Valid:", serializer.loads(token, max_age=1800))

# Expired: max_age=0 forces expiry immediately
try:
    serializer.loads(token, max_age=0)
except SignatureExpired as e:
    print("Expired as expected:", e)

# Tampered
try:
    serializer.loads(token[:-3] + "xyz", max_age=1800)
except BadSignature as e:
    print("Tamper detected:", e)
