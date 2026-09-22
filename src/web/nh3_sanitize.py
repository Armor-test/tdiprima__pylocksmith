"""
nh3: sanitize user-supplied HTML to prevent XSS. Rust-backed successor to the deprecated bleach.

Use for: rendering user content (comments, bios) as HTML. Allowlist tags; never blocklist.
"""

import nh3

user_content = '<script>console.log("Intruder!")</script><i>Welcome!</i><a href="javascript:alert(1)">x</a>'

print("Default allowlist:", nh3.clean(user_content))

print("Only <i>/<u>:", nh3.clean(user_content, tags={"i", "u"}))

print("Escape everything (plain text):", nh3.clean_text(user_content))

print("Contains HTML?", nh3.is_html(user_content))
