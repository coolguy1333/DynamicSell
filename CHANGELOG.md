# Changelog

All notable changes to this project will be documented in this file.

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
