from dynamicsell.engine import PriceInputs, calculate_price


def test_price_increases_when_stock_is_low() -> None:
    result = calculate_price(PriceInputs(base_price=10, stock=10, target_stock=100))
    assert result.price > 10


def test_price_decreases_when_stock_is_high() -> None:
    result = calculate_price(PriceInputs(base_price=10, stock=140, target_stock=100))
    assert result.price < 10


def test_price_clamps_to_bounds() -> None:
    result = calculate_price(
        PriceInputs(
            base_price=10,
            stock=0,
            target_stock=100,
            elasticity=2,
            max_multiplier=2,
        )
    )
    assert result.multiplier == 2
    assert result.price == 20


import math

import pytest

from dynamicsell.cli import main


@pytest.mark.parametrize("field", ["base_price", "elasticity", "min_multiplier", "max_multiplier", "stock", "target_stock"])
@pytest.mark.parametrize("bad", [math.nan, math.inf, -math.inf])
def test_engine_rejects_nan_and_infinity(field: str, bad: float) -> None:
    values = dict(base_price=10, stock=10, target_stock=100)
    values[field] = bad
    with pytest.raises(ValueError, match=f"{field} must be a finite number"):
        calculate_price(PriceInputs(**values))


def test_engine_rejects_non_numbers_and_overflow() -> None:
    with pytest.raises(ValueError, match="base_price must be a number"):
        calculate_price(PriceInputs(base_price="10", stock=10, target_stock=100))  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="too large"):
        calculate_price(PriceInputs(base_price=1e308, stock=0, target_stock=100, elasticity=2))



@pytest.mark.parametrize("field", ["base_price", "stock", "target_stock"])
def test_engine_rejects_ints_too_big_for_a_float(field: str) -> None:
    values = dict(base_price=10, stock=10, target_stock=100)
    values[field] = 10**400
    with pytest.raises(ValueError, match=f"{field} is too large"):
        calculate_price(PriceInputs(**values))


@pytest.mark.parametrize("args", [["10", "1" + "0" * 400, "100"], ["10", "10", "1" + "0" * 400]])
def test_cli_huge_stock_is_a_message_not_a_traceback(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(args)
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "is too large" in err
    assert "Traceback" not in err


@pytest.mark.parametrize("args", [
    ["nan", "10", "100"],
    ["inf", "10", "100"],
    ["10", "10", "100", "--elasticity", "nan"],
    ["10", "10", "100", "--min-multiplier=-inf"],  # a bare "-inf" would be read as an option name
    ["10", "10", "100", "--max-multiplier", "Infinity"],
])
def test_cli_rejects_nan_and_infinity_with_a_clear_error(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(args)
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "finite number (not NaN or infinity)" in err
    assert "Traceback" not in err


def test_cli_range_errors_are_messages_not_tracebacks(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["-5", "10", "100"])
    assert exc.value.code == 2
    assert "base_price must be > 0" in capsys.readouterr().err


def test_cli_still_prints_prices(capsys: pytest.CaptureFixture[str]) -> None:
    main(["100", "15", "50", "--elasticity", "0.4"])
    assert capsys.readouterr().out.strip() == "price=128.0 multiplier=1.280 pressure=0.700"


def test_project_urls_point_at_the_real_repo() -> None:
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    for name in ("pyproject.toml", "README.md"):
        text = (root / name).read_text()
        assert "github.com/example" not in text
    assert "https://github.com/coolguy1333/DynamicSell" in (root / "pyproject.toml").read_text()
