from src.notification_service import payment_message


def test_payment_message():
    assert payment_message(" A@B.com ", 5) == "To a@b.com: we received 5.00"
