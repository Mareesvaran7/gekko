"""Create and find users."""
from src.utils import make_id, normalize_email

_users = {}


def create_user(name, email):
    """Create a user and return it."""
    user = {"id": make_id("user", len(_users) + 1), "name": name, "email": normalize_email(email)}
    _users[user["id"]] = user
    return user


def get_user(user_id):
    """Return the user with this id, or None."""
    return _users.get(user_id)
