"""DynamicSell package."""

from importlib.metadata import PackageNotFoundError, version as _package_version

from .engine import PriceInputs, PriceResult, calculate_price

# The version lives only in pyproject.toml (release-please updates it); read it from the installed metadata.
try:
    __version__ = _package_version("dynamicsell")
except PackageNotFoundError:  # running from a source tree that isn't installed
    __version__ = "0.0.0+unknown"

__all__ = ["__version__", "PriceInputs", "PriceResult", "calculate_price"]
