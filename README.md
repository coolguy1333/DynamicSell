# DynamicSell

DynamicSell is an addon-oriented dynamic pricing toolkit that can be embedded into economy or shop plugins.

## Features

- Deterministic pricing engine based on stock pressure.
- Python package + CLI for simulation and balancing.
- Semantic versioning with one version source (`pyproject.toml`), released automatically.
- GitHub release artifacts (wheel + source tarball + checksums).
- Unit tests and CI workflow.

## Install

From source:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

From a tagged GitHub release artifact:

```bash
pip install https://github.com/coolguy1333/DynamicSell/releases/download/vX.Y.Z/dynamicsell-X.Y.Z-py3-none-any.whl
```

Replace `X.Y.Z` with a version from the [Releases page](https://github.com/coolguy1333/DynamicSell/releases), or download the wheel there and check it with `sha256sum -c checksums.txt`.

## Quick usage

Calculate a price from the command line:

```bash
dynamicsell 100 15 50 --elasticity 0.4
```

Example output:

```text
price=128.0 multiplier=1.280 pressure=0.700
```

## Project layout

- `src/dynamicsell/engine.py` - core pricing logic.
- `src/dynamicsell/cli.py` - command-line interface.
- `tests/` - automated tests.
- `docs/overview.md` - concept docs.
- `docs/releasing.md` - release process.

## Releases

Versions (`vMAJOR.MINOR.PATCH`, kept in `pyproject.toml`) and `CHANGELOG.md` are made automatically by [release-please](https://github.com/googleapis/release-please):

- Start every commit message and PR title with `fix:` (patch) or `feat:` (minor); use `feat!:` for a breaking change. Other types (`docs:`, `chore:`, `ci:`, `test:`...) don't make a release.
- Merge PRs with a **merge commit** (not squash), so every commit is counted.
- release-please keeps one open release PR with the next version and changelog. Merge it to ship: that updates `pyproject.toml`, tags `vX.Y.Z`, publishes the GitHub release with the wheel, source tarball and `checksums.txt`, and uploads to PyPI when the `PYPI_API_TOKEN` secret is set.

See `docs/releasing.md` for details.

## License

PolyForm Noncommercial 1.0.0, see [LICENSE](LICENSE). Free for personal, educational and other noncommercial use. Selling it or using it for profit requires written permission from Lawson Fingland (lawsonfingland@gmail.com).
