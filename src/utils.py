"""Small helpers shared by the services."""


def normalize_email(email):
    """Return the email trimmed and lower-cased."""
    return email.strip().lower()


def normalize_phone(phone):
    return "".join(c for c in phone if c.isdigit())


def format_amount(amount):
    """Format a money amount with two decimals."""
    return f"{amount:.2f}"


def make_id(prefix, number):
    """Build an id such as 'user-1'."""
    return f"{prefix}-{number}"
