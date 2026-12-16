"""Charge users."""
from user_service import get_user
from utils import PROMOS, format_amount, make_id, percent_off


def charge(user_id, amount, promo=None):
    """Charge a user, with an optional promo code, and return a receipt."""
    user = get_user(user_id)
    if user is None:
        raise ValueError("unknown user")
    print(f"charging {user_id} {amount} promo={promo}")
    discount = percent_off(amount, PROMOS[promo]) if promo else 0
    return {"id": make_id("pay", 1), "user_id": user["id"], "amount": format_amount(amount - discount),
            "discount": format_amount(discount)}
