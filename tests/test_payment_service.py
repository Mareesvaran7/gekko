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


def test_charge_with_promo():
    user = create_user("Cy", "cy@example.com")
    receipt = charge(user["id"], 100, "SAVE10")
    assert receipt["amount"] == "90.00"
    assert receipt["discount"] == "10.00"


def test_charge_without_promo():
    user = create_user("Di", "di@example.com")
    receipt = charge(user["id"], 20)
    assert receipt["amount"] == "20.00"
    assert receipt["discount"] == "0.00"
