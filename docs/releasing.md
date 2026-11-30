# Releasing DynamicSell

## Versioning

DynamicSell follows semantic versioning, worked out from conventional commit messages:

- `feat!:` or a `BREAKING CHANGE:` footer: `MAJOR`
- `feat:`: `MINOR`
- `fix:`: `PATCH`

The version is stored only in `pyproject.toml` (`[project] version`). The package reads it at runtime from its
installed metadata (`dynamicsell.__version__`). Don't edit it or `CHANGELOG.md` by hand.

## Release flow

1. Merge pull requests (with a merge commit, not squash) whose commits and titles are conventional commits.
2. On every push to `main`, release-please updates one open release PR with the next version and changelog.
3. Merge the release PR. release-please updates `pyproject.toml` and `CHANGELOG.md`, tags `vX.Y.Z` and publishes the
   GitHub release.
4. The `build` job in `.github/workflows/release.yml` then runs the tests, builds the wheel and source tarball, writes
   `checksums.txt` and attaches all three to the release.
5. If the `PYPI_API_TOKEN` secret is configured, the wheel and tarball are also uploaded to PyPI.

Nothing else pushes tags or publishes releases.

## Download verification

Each release includes a `checksums.txt` file so users can verify downloaded artifacts:

```bash
sha256sum -c checksums.txt
```

## GitHub secrets

- `PYPI_API_TOKEN` (optional): without it, releases go to GitHub only.
