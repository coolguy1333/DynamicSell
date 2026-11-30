import re

from dynamicsell import __version__


def test_version_is_semver_like() -> None:
    assert re.match(r"^\d+\.\d+\.\d+$", __version__)


def test_version_comes_from_pyproject() -> None:
    import pytest

    tomllib = pytest.importorskip("tomllib")  # Python 3.11+
    from pathlib import Path

    pyproject = tomllib.loads((Path(__file__).resolve().parent.parent / "pyproject.toml").read_text())
    assert "version" not in pyproject["project"].get("dynamic", [])
    assert __version__ == pyproject["project"]["version"]
