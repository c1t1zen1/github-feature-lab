"""labkit: tiny, dependency-free helpers used to exercise the lab's CI."""

from .text import slugify, truncate
from .version import bump

__all__ = ["slugify", "truncate", "bump"]
__version__ = "1.0.0"
