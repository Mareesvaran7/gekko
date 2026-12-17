"""Charge users."""
from user_service import get_user
from utils import fee_for, format_amount, make_id


def charge(user_id, amount, fee):
    """Charge a user, add the fee, and return a receipt."""
    user = get_user(user_id)
    if user is None:
        raise ValueError("unknown user")
    total = amount + fee
    print(f"charging {user_id} total={total}")
    return {
        "id": make_id("pay", 1),
        "user": user["id"],
        "amount": format_amount(total),
        "fee": format_amount(fee),
    }
