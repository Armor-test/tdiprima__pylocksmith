"""
itsdangerous.URLSafeSerializer: sign data so tampering is detectable.

Use for: cookies, hidden form fields, anything round-tripped through the client.
No expiry here; see itsdangerous_expiring.py for time-limited tokens.
"""

import secrets

from itsdangerous import BadSignature, URLSafeSerializer

s = URLSafeSerializer(secrets.token_urlsafe(32))

token = s.dumps({"user": "dany"})
print("Signed:", token)
print("Loaded:", s.loads(token))

try:
    s.loads(token[:-1] + "Z")
except BadSignature:
    print("Tampered token rejected")
