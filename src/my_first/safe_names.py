"""Helpers de slugification / nommage de fichiers sûrs."""

import re
import unicodedata


_slug_invalid = re.compile(r"[^a-z0-9]+")


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii")
    lowered = ascii_only.lower().strip()
    slug = _slug_invalid.sub("-", lowered).strip("-")
    return slug or "untitled"


def safe_filename(title: str, suffix: str = ".md") -> str:
    if suffix and not suffix.startswith("."):
        suffix = f".{suffix}"
    return f"{slugify(title)}{suffix}"
