import pytest

from economy.store import apply_discount, refund


def test_apply_discount_reduces_price():
    assert apply_discount(1250, 20) == 1000


def test_apply_discount_rejects_an_invalid_percentage():
    with pytest.raises(ValueError):
        apply_discount(1250, 150)


def test_refund_removes_coins():
    assert refund(100, 25) == 75


def test_refund_stops_at_zero_when_coins_were_already_spent():
    assert refund(20, 50) == 0
