"""Small helpers shared by the services."""


def normalize_email(email):
    """Return the email trimmed and lower-cased."""
    return email.strip().lower()


def format_amount(amount):
    """Format a money amount with two decimals and a comma between the thousands."""
    return f"{amount:,.2f}"


def make_id(prefix, number):
    """Build an id such as 'user-1'."""
    return f"{prefix}-{number}"
