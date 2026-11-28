import re
import unicodedata


def slugify(text: str, sep: str = "-") -> str:
    """Turn any title into a URL-safe slug: 'Hello, World!' -> 'hello-world'."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9]+", normalized.lower())
    return sep.join(words)
