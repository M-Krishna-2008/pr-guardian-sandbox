"""Tests for shopping cart subtotal calculation."""

from __future__ import annotations

import pytest
from shop.cart import CartItem, cart_subtotal


def test_cart_subtotal_basic() -> None:
    items = [
        CartItem(sku="book", unit_price=12.5, quantity=2),
        CartItem(sku="pen", unit_price=1.5, quantity=3),
    ]
    assert cart_subtotal(items) == 29.5


def test_cart_rejects_negative_quantity() -> None:
    with pytest.raises(ValueError):
        cart_subtotal([CartItem(sku="book", unit_price=5.0, quantity=-1)])
