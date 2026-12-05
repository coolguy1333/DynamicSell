"""Pricing engine used by DynamicSell."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class PriceInputs:
    """Input values used to compute item price updates."""

    base_price: float
    stock: int
    target_stock: int
    elasticity: float = 0.35
    min_multiplier: float = 0.5
    max_multiplier: float = 2.5


@dataclass(frozen=True)
class PriceResult:
    """Result of a DynamicSell price calculation."""

    price: float
    multiplier: float
    pressure: float


def _clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(value, upper))


def calculate_price(inputs: PriceInputs) -> PriceResult:
    """Calculate dynamic price from stock pressure.

    Higher stock than target decreases prices, while lower stock increases prices.
    """

    # NaN compares false with everything and inf overflows the math, so either would slip past the
    # range checks below and come out as a nonsense price.
    for name in ("base_price", "stock", "target_stock", "elasticity", "min_multiplier", "max_multiplier"):
        value = getattr(inputs, name)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be a number")
        try:
            finite = math.isfinite(value)
        except OverflowError:  # an int too big to fit in a float (e.g. 10**400)
            raise ValueError(f"{name} is too large") from None
        if not finite:
            raise ValueError(f"{name} must be a finite number (not NaN or infinity)")
    if inputs.base_price <= 0:
        raise ValueError("base_price must be > 0")
    if inputs.stock < 0 or inputs.target_stock <= 0:
        raise ValueError("stock must be >= 0 and target_stock must be > 0")
    if not 0 <= inputs.elasticity <= 2:
        raise ValueError("elasticity must be between 0 and 2")
    if inputs.min_multiplier <= 0 or inputs.max_multiplier < inputs.min_multiplier:
        raise ValueError("invalid multiplier bounds")

    pressure = (inputs.target_stock - inputs.stock) / inputs.target_stock
    multiplier = 1 + (pressure * inputs.elasticity)
    multiplier = _clamp(multiplier, inputs.min_multiplier, inputs.max_multiplier)
    price = round(inputs.base_price * multiplier, 2)
    if not math.isfinite(price):
        raise ValueError("base_price is too large to price")

    return PriceResult(price=price, multiplier=multiplier, pressure=pressure)
