"""
bleach: sanitize user-supplied HTML to prevent XSS.

Use for: rendering user content (comments, bios) as HTML. Whitelist tags; never blacklist.
Note: bleach is deprecated upstream; nh3 is the recommended successor with the same idea.
"""
import bleach
from icecream import ic

user_content = '<script>console.log("Intruder!")</script><i>Welcome!</i>'
sanitized = bleach.clean(user_content)
ic(sanitized)
# Output example: &lt;script&gt;console.log("Intruder!")&lt;/script&gt;<i>Welcome!</i>

# Whitelist certain tags for controlled formatting
sanitized_with_tags = bleach.clean(user_content, tags=["i", "u"])
ic(sanitized_with_tags)
