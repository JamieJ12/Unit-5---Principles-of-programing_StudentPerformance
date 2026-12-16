import re

EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def parse_mark(text):
    """Convert text to a mark between 0 and 100, or raise ValueError."""
    try:
        mark = float(text)
    except ValueError:
        raise ValueError(f"mark must be a number, got '{text}'") from None
    if not 0 <= mark <= 100:
        raise ValueError(f"mark must be between 0 and 100, got '{text}'")
    return mark


def check_email(address):
    """Raise ValueError if the address does not look like an email address."""
    if not EMAIL_PATTERN.fullmatch(address):
        raise ValueError(f"invalid email address '{address}'")
