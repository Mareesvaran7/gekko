from src.user_service import create_user, get_user


def test_create_user_normalizes_email():
    user = create_user("Ann", " Ann@Example.com ")
    assert user["email"] == "ann@example.com"
    assert user["id"].startswith("user-")
    assert get_user(user["id"]) == user
