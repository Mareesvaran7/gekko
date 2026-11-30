"""Charge users."""
from src.user_service import get_user
from src.utils import format_amount, make_id


def charge(user_id, amount):
    """Charge a user and return a receipt."""
    user = get_user(user_id)
    if user is None:
        raise ValueError("unknown user")
    return {"id": make_id("pay", 1), "user": user["id"], "amount": format_amount(amount)}
