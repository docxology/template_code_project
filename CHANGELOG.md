# Changelog

All notable changes to `template_code_project` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Warn and use field defaults for nonpositive iteration limits, tolerances and
  step sizes before starting optimization.
- Report completed optimizer updates in publication metadata and include a
  sole converging variant in both convergence rankings.
- Align CodeMeta and Zenodo versions with the package metadata.
- Document that the vendored Docker assets are reference-only and must be
  materialized at `infrastructure/docker/` before Compose use, add the root
  `.python-version` runtime pin, and test the Dockerfile dependency `COPY`
  inputs and materialized Compose build context offline.

## [3.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
