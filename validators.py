import re


def is_valid_email(value: str) -> bool:
    """Basic email format check."""
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return bool(re.match(pattern, value or ""))


def is_valid_german_zip(value: str) -> bool:
    """German postal codes have exactly 5 digits."""
    return bool(re.fullmatch(r"\d{5}", value or ""))
