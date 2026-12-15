# Changelog

All notable changes to this project will be documented in this file.

## [1.0.4](https://github.com/coolguy1333/DynamicSell/compare/v1.0.3...v1.0.4) (2026-12-15)


### Bug Fixes

* remove owner-specific setup details ([e515b82](https://github.com/coolguy1333/DynamicSell/commit/e515b821e41e471e749ed4f5f91745f56a6f4306))
* remove owner-specific setup details ([55e5eb8](https://github.com/coolguy1333/DynamicSell/commit/55e5eb8ef773792749cfd0391a9a50c02ee35db0))

## [1.0.3](https://github.com/coolguy1333/DynamicSell/compare/v1.0.2...v1.0.3) (2026-12-14)


### Bug Fixes

* replace personal email with routing address ([137393b](https://github.com/coolguy1333/DynamicSell/commit/137393ba9ac1c8d40e0fb9fb2521cf9e4f806f9f))
* replace personal email with routing address ([34d3ae4](https://github.com/coolguy1333/DynamicSell/commit/34d3ae48d9744845f18ab95e266280c275483807))

## [1.0.2](https://github.com/coolguy1333/DynamicSell/compare/v1.0.1...v1.0.2) (2026-12-05)


### Bug Fixes

* reject stock values too big for a float with a clear error ([5a19f76](https://github.com/coolguy1333/DynamicSell/commit/5a19f760095b4596ef4846dea0c10bdd345a6ffe))
* review fixes (huge stock traceback, workflow hardening) ([36f9879](https://github.com/coolguy1333/DynamicSell/commit/36f987922b67b2329512574c86bfba7294d3b80c))


### Documentation

* note in CLAUDE.md that CI runs on the homelab runner ([3ee8ea0](https://github.com/coolguy1333/DynamicSell/commit/3ee8ea0c7eb5a2c77b25a7cf4093ed2e0a1840c6))
* note in CLAUDE.md that CI runs on the homelab runner ([56cb4ef](https://github.com/coolguy1333/DynamicSell/commit/56cb4ef26fa2bb0b429a7fe014d3d0413995f0bb))

## [1.0.1](https://github.com/coolguy1333/DynamicSell/compare/v1.0.0...v1.0.1) (2026-11-30)


### Bug Fixes

* point the project URLs at github.com/coolguy1333/DynamicSell ([cff656b](https://github.com/coolguy1333/DynamicSell/commit/cff656b3e32f8d006cbe9a7e2f35469c287aec62))
* reject NaN and infinite inputs and use the real repo URLs ([8e8eb11](https://github.com/coolguy1333/DynamicSell/commit/8e8eb113b9a671f4418cc22322e3f1c2a8be92f6))
* reject NaN and infinite inputs with clear CLI errors ([cff656b](https://github.com/coolguy1333/DynamicSell/commit/cff656b3e32f8d006cbe9a7e2f35469c287aec62))

## [0.1.1] - 2026-04-05
### Added
- Single-source version module at `src/dynamicsell/_version.py`.
- Release checksum generation (`checksums.txt`) for downloadable artifact verification.

### Changed
- Build metadata now reads version dynamically from package source.
- Release docs and README now document exact version bump/tag/download flow.

## [0.1.0] - 2026-04-05
### Added
- Initial `dynamicsell` source package with price engine and CLI.
- Basic test suite.
- Release workflow and contributor documentation.
