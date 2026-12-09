"""Text helpers used by the publishing service."""

import re


def truncate(text: str, limit: int, suffix: str = "...") -> str:
    """Return ``text`` cut to exactly ``limit`` characters, ending in ``suffix``."""
    if limit < len(suffix):
        raise ValueError("limit must be at least the length of suffix")
    if len(text) <= limit:
        return text
    return text[: limit - len(suffix)] + suffix


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated slug of ``text``."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug.strip("-")
