from utils import format_amount, make_id, normalize_email


def test_normalize_email_trims_and_lowers():
    """normalize_email removes the spaces around the email and lower-cases it."""
    assert normalize_email("  Ann@Example.COM ") == "ann@example.com"


def test_format_amount_two_decimals():
    """format_amount shows whole and decimal amounts with two decimals."""
    assert format_amount(5) == "5.00"
    assert format_amount(12.5) == "12.50"


def test_make_id_joins_prefix_and_number():
    """make_id joins the prefix and the number with a hyphen."""
    assert make_id("user", 1) == "user-1"
    assert make_id("pay", 42) == "pay-42"
