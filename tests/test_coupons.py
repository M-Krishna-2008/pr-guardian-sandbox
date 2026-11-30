"""Tests for coupon validation and single-use enforcement."""

from __future__ import annotations

import pytest
from shop.coupons import apply_coupon


def test_coupon_single_use() -> None:
    redeemed: dict[str, set[str]] = {}
    first = apply_coupon(100.0, "SAVE10", "cust-1", redeemed)
    assert first == 90.0

    with pytest.raises(ValueError, match="already redeemed"):
        apply_coupon(90.0, "SAVE10", "cust-1", redeemed)
