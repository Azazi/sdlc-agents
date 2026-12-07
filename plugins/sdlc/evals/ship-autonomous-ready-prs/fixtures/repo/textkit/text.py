"""Text helpers used by the publishing service."""

import re


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated slug of ``text``."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug.strip("-")
