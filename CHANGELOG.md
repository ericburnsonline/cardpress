# Changelog

All notable changes to CardPress will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Initial CardPress project structure and documentation.
- Markdown-based flashcard content format.
- Example YAML category configuration with customizable
  category names, identifiers, and colors.
- Five-card educational sample collection covering science,
  electronics, geography, and vocabulary.
- Printable US Letter and A4 sample flashcard PDFs.
- Standalone US Letter and A4 printer calibration PDFs.
- Printable margin indicators and physical measurement
  reference lines.
- Front and back duplex alignment reference targets.
- README documentation describing project objectives,
  printable examples, and printing instructions.
- Development roadmap covering physical card publishing,
  collection management, content interoperability, and
  future digital learning applications.
- Proposed architecture for independently maintained
  public educational card collections.

### Changed

- Consolidated printable resources within the examples
  directory.
- Updated printable resource links to support both
  US Letter and A4 paper sizes.
- Reorganized Python and CardPress-specific gitignore rules.

### Security

- Added exclusions for private collections, local
  configuration, application state, backups, and
  generated PDF files.
- Explicitly allowlisted approved public sample and
  calibration PDFs.
- Established local-first privacy principles and separation
  of application source code from private user content.

## Changelog Conventions

Changes are grouped using the following categories when
applicable:

- **Added** - New functionality or resources.
- **Changed** - Changes to existing functionality.
- **Deprecated** - Functionality scheduled for removal.
- **Removed** - Removed functionality.
- **Fixed** - Bug fixes and corrections.
- **Security** - Security and privacy improvements.

Completed changes should be recorded under Unreleased until
an official release is prepared.

When a release is published, its changes should be moved
under a versioned heading with the release date.

Planned functionality belongs in [ROADMAP.md](ROADMAP.md).
Detailed implementation tasks and defects should be tracked
through GitHub Issues.

The changelog should reflect completed changes rather than
proposed functionality or unverified capabilities.
