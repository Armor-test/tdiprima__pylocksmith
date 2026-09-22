"""
hashids: reversible obfuscation of integer IDs for URLs.

Use for: hiding sequential IDs (/orders/7 -> /orders/aBcD3e) to deter enumeration.
NOT security: anyone with the salt decodes it. Use a real token for authorization.
"""
from hashids import Hashids
from icecream import ic

hashids_instance = Hashids(salt="secret_salt_value", min_length=6)
hashed_id = hashids_instance.encode(456)
unhashed_id = hashids_instance.decode(hashed_id)
ic(hashed_id)  # e.g., 'aBcD3eF'
ic(unhashed_id)  # (456,)
