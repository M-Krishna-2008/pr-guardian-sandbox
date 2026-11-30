"""Shopping cart subtotal calculation helper."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CartItem:
    """Single line item in a customer's shopping cart."""

    sku: str
    unit_price: float
    quantity: int = 1


def cart_subtotal(items: list[CartItem]) -> float:
    """Return total pre-discount price for all cart items."""
    total = 0.0
    for item in items:
        if item.quantity < 0 or item.unit_price < 0:
            raise ValueError("Item price and quantity must be non-negative")
        total += item.unit_price * item.quantity
    return round(total, 2)
