import pytest

from payment_service import charge
from user_service import create_user


def test_charge_returns_receipt():
    user = create_user("Bob", "bob@example.com")
    receipt = charge(user["id"], 5, 1.0)
    assert receipt["amount"] == "6.00"
    assert receipt["fee"] == "1.00"
    assert receipt["id"] == "pay-1"


def test_charge_unknown_user():
    with pytest.raises(ValueError):
        charge("user-999", 5, 1.0)
