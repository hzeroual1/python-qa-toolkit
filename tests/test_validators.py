import pytest
from validators import is_valid_email, is_valid_german_zip


@pytest.mark.parametrize("email,expected", [
    ("user@example.com", True),
    ("first.last+tag@mail.de", True),
    ("no-at-sign.com", False),
    ("", False),
    (None, False),
])
def test_is_valid_email(email, expected):
    assert is_valid_email(email) == expected


@pytest.mark.parametrize("zip_code,expected", [
    ("27753", True),
    ("1234", False),
    ("123456", False),
    ("ABCDE", False),
])
def test_is_valid_german_zip(zip_code, expected):
    assert is_valid_german_zip(zip_code) == expected
