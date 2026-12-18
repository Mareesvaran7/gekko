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


def test_each_charge_gets_its_own_receipt_id():
    user = create_user("Dee", "dee@example.com")
    first = charge(user["id"], 5)
    second = charge(user["id"], 5)
    assert first["id"] != second["id"]
    assert second["id"] == "pay-" + str(int(first["id"].split("-")[1]) + 1)

