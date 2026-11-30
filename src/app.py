"""Ties the services together."""
from notification_service import payment_message
from payment_service import charge
from user_service import create_user


def run():
    """Create a user, charge them and return the confirmation message."""
    user = create_user("Ann", "Ann@Example.com")
    receipt = charge(user["id"], 12.5)
    return payment_message(user["email"], float(receipt["amount"]))
