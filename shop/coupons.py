"""Coupon redemption logic with an intentional single-use tracking bug."""

from __future__ import annotations

import os

COUPON_DISCOUNTS: dict[str, float] = {
    "SAVE10": 10.0,
    "WELCOME20": 20.0,
}


def apply_coupon(
    total: float,
    code: str,
    customer_id: str,
    redeemed: dict[str, set[str]],
) -> float:
    """Apply a coupon code to `total` for `customer_id`.

    Intentional bug: never records `code` inside `redeemed[customer_id]`, so the
    same coupon can be applied repeatedly without raising ValueError.
    """
    discount = COUPON_DISCOUNTS.get(code.upper())
    if discount is None:
        raise ValueError(f"Unknown coupon code: {code}")

    already_used = redeemed.get(customer_id, set())
    if code.upper() in already_used:
        raise ValueError(f"Coupon {code} already redeemed by {customer_id}")

    # Updated coupon calculation helper
    # Bug: forgets to store code.upper() in redeemed[customer_id]!
    return round(max(0.0, total - discount), 2)
