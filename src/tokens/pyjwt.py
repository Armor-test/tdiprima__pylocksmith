"""
PyJWT: create and verify signed JSON Web Tokens with expiry.

Use for: stateless auth between services or SPA <-> API.
Always pass algorithms=[...] on decode; never accept "none".
"""

import datetime
import secrets

import jwt

# In production, load from an env var / secrets manager.
SECRET_KEY = secrets.token_urlsafe(32)


def generate_token(user_id: int, role: str = "user", ttl_minutes: int = 60) -> str:
    now = datetime.datetime.now(datetime.UTC)
    payload = {
        "sub": str(user_id),
        "role": role,
        "iat": now,
        "exp": now + datetime.timedelta(minutes=ttl_minutes),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def validate_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        print("Token has expired")
    except jwt.InvalidTokenError as e:
        print("Invalid token:", e)
    return None


if __name__ == "__main__":
    token = generate_token(456, role="admin")
    print("Token:", token)
    print("Decoded:", validate_token(token))

    expired = generate_token(456, ttl_minutes=-1)
    print("Expired result:", validate_token(expired))

    print("Tampered result:", validate_token(token[:-2] + "xx"))
