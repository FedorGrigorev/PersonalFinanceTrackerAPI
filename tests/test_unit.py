import pytest
from app import validate_amount, validate_category_name


def test_validate_amount_success():
    assert validate_amount("49.99") == 49.99
    assert validate_amount(100) == 100.0


def test_validate_amount_invalid_error_handling():
    with pytest.raises(ValueError, match="must be a valid number"):
        validate_amount("abc")
    with pytest.raises(ValueError, match="greater than zero"):
        validate_amount("-15.00")
    with pytest.raises(ValueError, match="greater than zero"):
        validate_amount(0)


def test_validate_category_name_success():
    assert validate_category_name(" Food ") == "Food"


def test_validate_category_name_invalid_error_handling():
    with pytest.raises(ValueError, match="cannot be empty"):
        validate_category_name("")
    with pytest.raises(ValueError, match="cannot be empty"):
        validate_category_name("   ")