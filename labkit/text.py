import re
import unicodedata


def slugify(text: str, sep: str = "-") -> str:
    """Turn any title into a URL-safe slug: 'Hello, World!' -> 'hello-world'."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9]+", normalized.lower())
    return sep.join(words)


def truncate(text: str, width: int, ellipsis: str = "…") -> str:
    """Shorten text to at most `width` characters, ending with an ellipsis if cut."""
    if width < len(ellipsis):
        raise ValueError("width must fit the ellipsis")
    if len(text) <= width:
        return text
    return text[: width - len(ellipsis)].rstrip() + ellipsis
