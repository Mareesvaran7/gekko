import pytest

from payment_service import charge
from user_service import create_user


def test_charge_returns_receipt():
    user = create_user("Bob", "bob@example.com")
    receipt = charge(user["id"], 5)
    assert receipt["amount"] == "5.00"
    assert receipt["id"] == "pay-1"


def test_charge_unknown_user():
    with pytest.raises(ValueError):
        charge("user-999", 5)


def test_charge_large_amount_has_thousands_separator():
    user = create_user("Cy", "cy@example.com")
    receipt = charge(user["id"], 1234.5)
    assert receipt["amount"] == "1,234.50"
