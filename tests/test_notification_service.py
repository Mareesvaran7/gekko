from notification_service import payment_message


def test_payment_message():
    assert payment_message(" A@B.com ", 5) == "To a@b.com: we received 5.00"


def test_payment_message_large_amount():
    assert payment_message("a@b.com", 1234.5) == "To a@b.com: we received 1,234.50"
