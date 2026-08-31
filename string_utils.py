"""A tiny collection of string utility functions."""


def is_palindrome(text: str) -> bool:
    """Return True if `text` reads the same forwards and backwards (ignoring case)."""
    normalized = text.lower()
    return normalized == normalized[::-1]


def reverse_string(text: str) -> str:
    """Return `text` reversed."""
    return text[::-1]


def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in `text`, case-insensitive."""
    return sum(1 for char in text.lower() if char in "aeiou")


def to_snake_case(text: str) -> str:
    """Convert a space-separated string to snake_case."""
    return "_".join(text.lower().split())
