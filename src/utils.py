"""Small helpers shared by the services."""


def normalize_email(email):
    """Return the email trimmed and lower-cased."""
    return email.strip().lower()


def format_amount(amount, currency):
    """Format a money amount with its currency and two decimals."""
    return f"{currency} {amount:.2f}"


def default_currency():
    return "USD"


def make_id(prefix, number):
    """Build an id such as 'user-1'."""
    return f"{prefix}-{number}"
