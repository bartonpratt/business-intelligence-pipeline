# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog
and this project follows Semantic Versioning.

## [Unreleased]

### Added
### Changed
### Fixed
### Removed

---

## [0.1.0] - 2026-01-05

### Added
- Initial data pipeline structure
- CSV data ingestion
- Data cleaning and normalization
- Multi-level data analysis (employee, department, region)
- Pydantic schemas for analysis contracts
- Gemini AI integration for insight generation
- Structured logging with file and console output
- Structured JSON logging with run_id
- `logging_utils.py` for reusable logger setup

### Changed
- Refactored analysis output from raw dicts to Pydantic models
- Separated AI logic into a dedicated module
- Pipeline logging now JSON-based
- Unicode-safe logs

### Fixed
- Unicode logging issues on Windows
- AI prompt formatting errors with nested models
