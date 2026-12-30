# Changelog

All notable changes to CardPress will be documented in this file.

The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

#### Core Application

- Initial functional Python application for physical
  flashcard publishing.
- Structured Markdown question-and-answer parsing.
- Permanent, manually assigned card identifiers.
- Category and subcategory support.
- Optional alternative question wording.
- Basic inline bold and italic formatting.
- External YAML category configuration.
- Configurable category names, prefixes, and colors.
- Individual card selection.
- Multiple category selection.
- Category-based sheet grouping.
- Command-line help and usage options.
- Python dependency requirements.

#### PDF Generation and Printing

- Exact 3x5-inch physical flashcard dimensions.
- Four-card and five-card US Letter page layouts.
- Double-sided question-and-answer PDF generation.
- Mirrored front and back card positioning.
- Landscape and rotated card orientations.
- Color and monochrome category indicators.
- Option to disable category indicators.
- Crop marks and full cutting lines.
- Option to disable cutting guides.
- Horizontal and vertical back-page alignment corrections.
- Support for partially filled sheets.
- Automatic creation of output directories.

#### Printer Calibration

- Standalone US Letter calibration PDF generation.
- Pre-generated US Letter and A4 calibration documents.
- Printable margin reference guides.
- Physical measurement reference bars.
- Front and back duplex alignment targets.
- Metric margin references for A4 compatibility.
- Documented printer calibration and correction procedures.

#### Validation and Error Handling

- Card identifier format validation.
- Duplicate card identifier detection within a source file.
- Category configuration validation.
- Required question and answer validation.
- Category name consistency checks.
- Supported metadata validation.
- Printable content overflow detection.
- Validation-only command-line mode.
- Descriptive error messages and process exit codes.

#### Examples and Educational Content

- Five-card general educational sample collection.
- Example cards covering science, electronics,
  geography, and vocabulary.
- Example YAML category configuration.
- Pre-generated US Letter sample flashcard PDF.
- Pre-generated A4 sample flashcard PDF.
- Public calibration PDFs for both paper formats.
- Reusable ChatGPT and AI content generation prompt.
- Professional education and Sales Engineering
  card authoring examples.

#### Automated Testing

- Initial six-test automated regression suite using unittest.
- Markdown parsing tests.
- Card geometry and non-overlapping layout tests.
- Duplex position transformation tests.
- Category grouping tests.
- Missing configuration tests.
- Duplicate identifier tests.
- PDF generation tests.
- Temporary directories for generated test files.
- Explicit UTF-8 encoding for test content.
- GitHub Actions continuous integration workflow.
- Proposed cross-platform test coverage for Windows,
  Linux, and macOS using Python 3.11 through 3.14.
- Automated command-line sample validation.
- Automated sample PDF generation.
- Automated printer calibration PDF generation.
- GitHub Actions status badge in README.

#### Documentation

- Project overview and installation instructions.
- Development roadmap.
- Architecture and technical design document.
- Markdown content format specification.
- Reusable AI-assisted card authoring prompt.
- Physical flashcard printing guide.
- Printer calibration and alignment guide.
- Prototype installation and usage guide.
- Automated and physical testing guide.
- Contribution and development guidelines.
- MIT software license.

#### Future Architecture Planning

- Documented architecture for portable card collections.
- Planned automatic card identifier registration.
- Planned revision tracking and incremental printing.
- Proposed cardpress-decks educational content repository.
- Proposed tag-based classification and curated learning paths.
- Planned content import and export capabilities.
- Shared content specification for future applications.
- Optional AI integration principles.
- Long-term browser-based and mobile learning vision.

These architectural plans are documented design objectives,
not implemented application features.

### Changed

- Consolidated printable resources within the examples
  directory.
- Updated printable resource links for US Letter and A4.
- Consolidated and reorganized Python and CardPress-specific
  gitignore rules.
- Updated README to reflect the functional Python prototype.
- Expanded installation and command-line usage examples.
- Separated implemented functionality from planned features.
- Distinguished automated software testing from physical
  printer acceptance testing.

### Fixed

- Corrected obsolete printer calibration PDF paths.
- Corrected the GitHub Actions workflow directory path.
- Removed duplicate gitignore exclusions.
- Corrected documentation references to printable resources.

### Security

- Added gitignore exclusions for private collections,
  local configuration, application state, backups,
  and generated documents.
- Explicitly allowlisted approved public sample and
  calibration PDFs.
- Established local-first privacy and data ownership
  principles.
- Separated public application source code from private
  educational collections.
- Limited GitHub Actions workflow permissions to
  read-only repository access.
- Disabled persistence of checkout credentials within
  the automated testing workflow.

### Known Limitations

- The current application uses command-line arguments
  rather than interactive numbered menus.
- Card identifiers must be assigned manually.
- Each invocation processes one Markdown source file.
- Native A4 PDF generation is not yet implemented.
- A4 examples are available as pre-generated PDFs.
- Categories are tied to card identifier prefixes.
- Extended metadata and tags are not yet supported.
- Category grouping produces a single PDF containing
  multiple category-specific sheets.
- Existing output PDF files may be overwritten.
- Persistent printer profiles are not yet implemented.
- Automatic revision tracking and incremental printing
  are not yet implemented.
- Physical printer acceptance testing remains outstanding.

See [ROADMAP.md](ROADMAP.md) for planned enhancements.

## Changelog Conventions

Changes are grouped using the following categories when
applicable:

- **Added** - New functionality or resources.
- **Changed** - Changes to existing functionality.
- **Deprecated** - Functionality scheduled for removal.
- **Removed** - Removed functionality.
- **Fixed** - Bug fixes and corrections.
- **Security** - Security and privacy improvements.

Known limitations may also be documented when useful.

Completed changes should be recorded under Unreleased
until an official release is prepared.

When a release is published, its changes should be moved
under a versioned heading with the release date.

Planned functionality belongs in [ROADMAP.md](ROADMAP.md).
Detailed implementation tasks and defects should be tracked
through GitHub Issues.

The changelog should reflect completed changes rather than
proposed functionality or unverified capabilities.
