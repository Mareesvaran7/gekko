"""Build the messages sent to users."""
from utils import format_amount, normalize_email


def payment_message(email, amount, fee=0):
    """Return the text sent after a payment."""
    return f"To {normalize_email(email)}: we received {format_amount(amount)} (fee {format_amount(fee)})"
