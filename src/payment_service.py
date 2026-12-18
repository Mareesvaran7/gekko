"""Charge users."""
from itertools import count

from user_service import get_user
from utils import format_amount, make_id

_payment_numbers = count(1)


def charge(user_id, amount):
    """Charge a user and return a receipt."""
    user = get_user(user_id)
    if user is None:
        raise ValueError("unknown user")
    return {"id": make_id("pay", next(_payment_numbers)), "user": user["id"], "amount": format_amount(amount)}
