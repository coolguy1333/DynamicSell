"""CLI entry-point for DynamicSell."""

from __future__ import annotations

import argparse
import math

from .engine import PriceInputs, calculate_price


def finite_float(text: str) -> float:
    """argparse type: a float that is not NaN or infinity (float() accepts "nan" and "inf")."""
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number") from None
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError(f"{text!r} is not allowed: use a finite number (not NaN or infinity)")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Calculate DynamicSell prices")
    parser.add_argument("base_price", type=finite_float, help="Base item price")
    parser.add_argument("stock", type=int, help="Current stock")
    parser.add_argument("target_stock", type=int, help="Target stock level")
    parser.add_argument("--elasticity", type=finite_float, default=0.35)
    parser.add_argument("--min-multiplier", type=finite_float, default=0.5)
    parser.add_argument("--max-multiplier", type=finite_float, default=2.5)
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = calculate_price(
            PriceInputs(
                base_price=args.base_price,
                stock=args.stock,
                target_stock=args.target_stock,
                elasticity=args.elasticity,
                min_multiplier=args.min_multiplier,
                max_multiplier=args.max_multiplier,
            )
        )
    except ValueError as exc:  # out-of-range inputs: a clear message and exit code 2, not a traceback
        parser.error(str(exc))
    print(f"price={result.price} multiplier={result.multiplier:.3f} pressure={result.pressure:.3f}")


if __name__ == "__main__":
    main()
