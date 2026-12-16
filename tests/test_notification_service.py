from notification_service import payment_message


def test_payment_message():
    assert payment_message(" A@B.com ", 5, 0) == "To a@b.com: we received 5.00 (discount 0.00)"
