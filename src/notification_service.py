"""Build the messages sent to users."""
from src.utils import format_amount, normalize_email


def payment_message(email, amount):
    """Return the text sent after a payment."""
    return f"To {normalize_email(email)}: we received {format_amount(amount)}"
