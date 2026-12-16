"""Charge users."""
from user_service import get_user
from utils import default_currency, format_amount, make_id


def charge(user_id, amount):
    """Charge a user and return a receipt."""
    user = get_user(user_id)
    return {"id": make_id("pay", 1), "user": user["id"], "amount": format_amount(amount, default_currency())}
