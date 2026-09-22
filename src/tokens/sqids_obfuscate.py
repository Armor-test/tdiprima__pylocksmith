"""
sqids: reversible obfuscation of integer IDs for URLs. Successor to the retired hashids.

Use for: hiding sequential IDs (/orders/7 -> /orders/aBcD3e) to deter enumeration.
NOT security: anyone with the alphabet decodes it. Use a real token for authorization.
"""

from sqids import Sqids

sqids = Sqids(min_length=6)  # optionally pass a shuffled alphabet= to make it app-specific

encoded = sqids.encode([456])
print("Encoded:", encoded)
print("Decoded:", sqids.decode(encoded))

# Multiple ids in one string (e.g. tenant + record)
print("Composite:", sqids.encode([42, 456]), "->", sqids.decode(sqids.encode([42, 456])))
