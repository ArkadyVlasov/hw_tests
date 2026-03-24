import pytest
from src.phone_utils import normalize_phone

@pytest.mark.parametrize("input_phone, expected", [
    ("+7(495)123-45-67", "+7(495)123-45-67"),
    ("8(926)765-43-21 доб.123", "+7(926)765-43-21 доб.123"),
    ("4951234567", "+7(495)123-45-67"),
    ("+7 495 987 65 43", "+7(495)987-65-43"),
    ("", ""),
])
def test_normalize_phone(input_phone, expected):
    assert normalize_phone(input_phone) == expected
    