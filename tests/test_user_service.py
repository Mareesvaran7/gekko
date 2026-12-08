from user_service import create_user, get_user


def test_create_user_normalizes_email():
    user = create_user("Ann", " Ann@Example.com ", "555-010-1000")
    assert user["email"] == "ann@example.com"
    assert user["id"].startswith("user-")
    assert get_user(user["id"]) == user


def test_create_user_stores_phone():
    """The phone number is stored without spaces, brackets or dashes."""
    user = create_user("Ann", "ann@example.com", "(555) 010-2000")
    assert user["phone"] == "5550102000"
