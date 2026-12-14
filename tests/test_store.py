import pytest

from economy.store import apply_discount, bundle_price, refund


def test_apply_discount_reduces_price():
    assert apply_discount(1250, 20) == 1000


def test_apply_discount_rejects_an_invalid_percentage():
    with pytest.raises(ValueError):
        apply_discount(1250, 150)


def test_refund_removes_coins():
    assert refund(100, 25) == 75


def test_refund_stops_at_zero_when_coins_were_already_spent():
    assert refund(20, 50) == 0


def test_bundle_price_without_discount():
    assert bundle_price([400, 600], discount_pct=0) == 1000
