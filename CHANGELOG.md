# Changelog

All notable changes to the World Cup 2026 Predictor project will be documented in this file.

The format is based on Keep a Changelog, and the project follows Semantic Versioning.

## [Unreleased]

### Planned

- Unified frontend design system.
- Match prediction page redesign.
- Improved visualization of match probabilities.
- Responsive layouts.
- National team and player information pages.
- Group-stage information and simulation.
- Match calendar.
- Public deployment.

## [0.3.0] — UI/UX Redesign (pre-release)

This entry documents the current milestone work. It is not a published release.

### Added

- Modular frontend Design System with shared Jinja2 layout, navigation and footer.
- Responsive Home and Predictor interfaces with local SVG flags and optimized hero asset.
- Methodology page documenting the implemented Elo, probability and goal-simulation baseline.
- Regression coverage for accessible navigation, methodology rendering and frontend resource contracts.

### Changed

- Simplified the functional navigation to Inicio, Predictor and Metodología.
- Removed obsolete visual resources from the production static tree.
- Updated README and design documentation to reflect the current implementation.

### Limitations

- This entry does not declare a release or deployment.
- Predictive accuracy and calibration have not been evaluated.

## [0.2.0] — Functional Restoration

This version restores and modernizes the original World Cup 2026 Predictor while preserving its legacy statistical methodology and historical datasets.

The primary objective is to establish a functional, reproducible, and tested baseline for subsequent product development and statistical model improvements.

### Added

- SHA-256 integrity verification for both historical Elo ranking datasets.
- Protection against accidental overwriting of the operational Elo baseline.
- Automated regression tests for probability calculations and API contracts.
- Structured API input validation.
- Validation for malformed JSON, missing fields, invalid team identifiers, and duplicate team selections.
- Dynamic team catalog endpoint.
- Automatic population of team selectors from the operational Elo ranking.
- Experimental group-stage simulation tests.
- Explicit application debug configuration.
- HTTP security headers.
- Spanish localization for all 48 operational national team display names.
- Localized user-facing API error messages.
- Optional data engineering dependency configuration.
- Repository migration regression tests.
- Technical documentation covering baseline integrity, application configuration, group simulation, and datasets.
- A standardized automated test discovery command.

### Changed

- Reorganized datasets into `data/baselines/`, `data/raw/`, and `data/processed/`.
- Moved standalone utilities into `scripts/`.
- Centralized automated tests in `tests/`.
- Migrated static resources to Flask's static directory.
- Updated HTML templates to use Flask-generated resource URLs.
- Updated frontend navigation to reference valid application routes.
- Replaced hardcoded team selectors with a dynamic catalog.
- Improved filesystem path resolution using module-relative paths.
- Standardized the web application interface in Spanish.
- Preserved canonical team identifiers independently of localized display names.
- Replaced unsafe dynamic DOM rendering with safer DOM operations.
- Separated base application dependencies from optional database dependencies.
- Replaced the manual HTTP diagnostic dependency with Python standard-library utilities.
- Renamed legacy scripts to better reflect their responsibilities.

### Fixed

- Incorrect mapping of draw and Team B victory probabilities in the prediction API.
- Invalid team identifiers caused by inconsistent hardcoded team names.
- Missing validation of simulation requests.
- Broken Flask static resource references.
- Navigation links targeting unavailable or invalid routes.
- Incorrect function invocation in the experimental group simulator.
- Import-time execution of relocated standalone scripts.
- Fragile dataset paths dependent on the current working directory.
- Cross-platform line-ending inconsistencies affecting protected baseline hashes.

### Removed

- Unrestricted global CORS configuration.
- Unused Flask-CORS dependency.
- Unused direct NumPy import and dependency declaration.
- Redundant hardcoded frontend team catalogs.
- Legacy script entry points replaced by organized module-based utilities.

### Security

- Disabled application debug mode by default.
- Introduced explicit debug activation through configuration.
- Preserved database credential isolation through environment variables.
- Added `X-Content-Type-Options: nosniff`.
- Added `X-Frame-Options: DENY`.
- Added `Referrer-Policy: no-referrer`.
- Improved frontend DOM handling.
- Preserved same-origin frontend and backend communication.

### Data Integrity

- Preserved both historical Elo ranking datasets byte-for-byte.
- Preserved the operational 48-team ranking.
- Preserved the secondary 284-team ranking.
- Preserved all historical match, goalscorer, shootout, and team-name datasets.
- Preserved both original and enriched player datasets.
- Preserved the original player source document.
- Maintained baseline overwrite protection after repository migration.
- Documented unresolved dataset provenance and licensing considerations.

### Testing and Validation

- Introduced 59 automated regression tests across nine test modules.
- Verified protected Elo baseline hashes.
- Verified historical dataset integrity after relocation.
- Validated application endpoints using Flask's test client.
- Validated dependency installation in an isolated virtual environment.
- Verified base and optional dependency consistency using `pip check`.

### Known Limitations

- PostgreSQL ingestion workflows were not executed during restoration validation.
- Full tournament simulation remains unimplemented.
- The experimental group simulator is not integrated into the web interface.
- Comprehensive historical model evaluation remains pending.
- Public deployment and frontend redesign remain pending.
- Third-party licensing and redistribution rights require verification.

## [0.1.0-legacy] — Legacy Baseline

Preserved snapshot of the original World Cup 2026 Predictor developed in June 2026.

This version serves as the historical reference point for the restoration and subsequent development of the project.

### Included

- Original Flask web application.
- Elo-based national team ranking generation.
- Match outcome probability estimation.
- Stochastic match score simulation.
- Command-line match predictor.
- Experimental group-stage simulator.
- Historical football datasets.
- Player data and PostgreSQL ingestion utilities.
- Original frontend templates and multimedia resources.

### Known Limitations

- Incorrect API probability mapping.
- Incomplete input validation.
- Hardcoded frontend team selectors.
- Broken static resource and navigation references.
- Experimental group simulation defects.
- Limited automated testing.
- Fragile filesystem paths.
- Unorganized repository structure.
- Incomplete technical documentation.

[Unreleased]: https://github.com/jzerotoml/world-cup-predictor/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/jzerotoml/world-cup-predictor/compare/v0.1.0-legacy...v0.2.0
[0.1.0-legacy]: https://github.com/jzerotoml/world-cup-predictor/releases/tag/v0.1.0-legacy
