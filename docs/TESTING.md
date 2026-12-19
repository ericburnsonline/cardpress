# CardPress Testing Guide

## Overview

CardPress testing combines automated software tests,
generated document inspection, and physical printer testing.

Automated tests can verify content processing, document
geometry, and application behavior. Physical testing is
required to verify printer compatibility, cardstock feeding,
duplex registration, and finished card quality.

Passing automated tests does not guarantee successful
physical printing.

## Testing Objectives

- Verify accurate Markdown content parsing.
- Preserve card identifiers and user content.
- Validate category configuration.
- Detect invalid or incomplete card definitions.
- Generate correctly sized PDF documents.
- Verify card placement and duplex transformations.
- Prevent silent content loss.
- Protect user files during automated modifications.
- Maintain cross-platform compatibility.
- Prevent regressions as functionality evolves.

## Testing Environment

CardPress targets Python 3.11 and later.

Target operating systems include:

- Windows.
- Linux.
- macOS.

Additional testing on Raspberry Pi and other Linux-based
systems is encouraged.

Use an isolated Python virtual environment when developing
or testing the application.

Install application dependencies using:

    python -m pip install -r requirements.txt

Automated tests should use temporary directories and
neutral educational sample content.

Tests must not depend on private collections, personal
printer configurations, or user-specific filesystem paths.

## Automated Regression Testing

CardPress uses Python's built-in unittest framework for
initial automated regression testing.

Once the application and test suite are installed, run:

    python -m unittest discover -s tests -v

The expected test directory structure is:

    tests/
      test_cardpress.py

Additional test modules may be introduced as the application
grows.

Run the automated test suite before submitting significant
code changes or preparing a release.

Test failures should be investigated rather than suppressed
to obtain a successful test result.

## Prototype Test Coverage

The initial prototype should be tested in the following areas.

### Markdown Parsing

- [ ] Parse a single registered card.
- [ ] Parse multiple cards within one file.
- [ ] Parse cards from different categories.
- [ ] Parse optional subcategories.
- [ ] Parse alternative question wording.
- [ ] Parse answer bullets.
- [ ] Parse revision information.
- [ ] Handle blank lines and whitespace.
- [ ] Handle a final card without a trailing separator.
- [ ] Handle Windows and Unix line endings.
- [ ] Handle supported Unicode characters.
- [ ] Report missing questions or answers.
- [ ] Detect duplicate card identifiers.

### Category Configuration

- [ ] Load valid YAML category definitions.
- [ ] Resolve category names and prefixes.
- [ ] Load valid hexadecimal color values.
- [ ] Handle missing configuration files.
- [ ] Report malformed YAML.
- [ ] Report unknown categories.
- [ ] Report invalid category definitions.

### Card Selection

- [ ] Select all cards.
- [ ] Select cards by category.
- [ ] Select individual card identifiers.
- [ ] Handle selections containing multiple cards.
- [ ] Handle empty selections.
- [ ] Report unknown card identifiers.

### PDF Generation

- [ ] Generate a valid PDF document.
- [ ] Verify US Letter page dimensions.
- [ ] Verify exact 3x5-inch card dimensions.
- [ ] Generate the four-card layout.
- [ ] Generate the five-card layout.
- [ ] Verify card positions do not overlap.
- [ ] Verify all card boundaries fit within the page.
- [ ] Verify front and back page pairing.
- [ ] Verify mirrored duplex positions.
- [ ] Verify rotated card transformations.
- [ ] Verify partially filled sheets.
- [ ] Verify category indicators.
- [ ] Verify crop marks and cutting lines.
- [ ] Verify horizontal back-page corrections.
- [ ] Verify vertical back-page corrections.
- [ ] Generate a printer calibration PDF.

These checklists define intended test coverage.

An unchecked item does not necessarily indicate a known
defect. It may identify functionality that has not yet
been tested or implemented.

## PDF Geometry Tests

Physical dimensions are important to CardPress.

The standard card dimensions are:

| Measurement | Expected value |
|---|---|
| Width | 5 inches |
| Height | 3 inches |
| Width | 127 mm |
| Height | 76.2 mm |
| PDF width | 360 points |
| PDF height | 216 points |

PDF page dimensions:

| Paper | Width in points | Height in points |
|---|---|---|
| US Letter | 612 | 792 |
| A4 | Approximately 595.28 | Approximately 841.89 |

Native A4 generation within the application is planned.

The existing standalone A4 examples should be inspected
independently of the initial US Letter generator.

Geometry tests should verify:

- Correct card dimensions.
- Correct rotated dimensions.
- No overlapping card interiors.
- Card boundaries remain within the page.
- Correct front and back transformations.
- Preservation of card dimensions after alignment corrections.
- Correct handling of unused card positions.

Crop marks should be evaluated separately from physical
card boundaries because they may extend into surrounding
page margins.

## Print Batch Test Cases

Test different card quantities to verify pagination and
handling of partially filled sheets.

Expected results for the five-card layout:

| Cards | Physical sheets | PDF pages |
|---|---|---|
| 1 | 1 | 2 |
| 4 | 1 | 2 |
| 5 | 1 | 2 |
| 6 | 2 | 4 |
| 10 | 2 | 4 |
| 11 | 3 | 6 |
| 20 | 4 | 8 |

Expected results for the four-card layout:

| Cards | Physical sheets | PDF pages |
|---|---|---|
| 1 | 1 | 2 |
| 4 | 1 | 2 |
| 5 | 2 | 4 |
| 8 | 2 | 4 |
| 9 | 3 | 6 |
| 20 | 5 | 10 |

These expectations assume that selected cards may share
sheets and that category-specific sheet separation is
not enabled.

Every physical sheet requires a front and back PDF page.

Unused positions must not cause questions and answers
to become incorrectly paired.

## Generated Document Inspection

Automated tests cannot fully evaluate visual quality.

Generated PDFs should also be inspected using a PDF viewer.

Verify that:

- [ ] Card identifiers are readable.
- [ ] Category labels are correct.
- [ ] Questions are prominent and readable.
- [ ] Answers are legible.
- [ ] Alternative questions are properly formatted.
- [ ] Text does not overlap.
- [ ] Text remains within card boundaries.
- [ ] Category indicators are visible.
- [ ] Cutting guides appear in appropriate locations.
- [ ] Rotated cards have the intended orientation.
- [ ] No content is silently truncated.
- [ ] Unused card positions remain blank.

Test content should include both short factual answers
and longer conceptual answers.

Exceptionally long content should also be tested to
evaluate wrapping, font adjustment, and overflow handling.

## Public Test Resources

The repository includes neutral educational examples
that can be used for manual testing.

| Resource | Location |
|---|---|
| Sample Markdown deck | ../examples/sample.md |
| Category configuration | ../categories.example.yaml |
| US Letter sample | ../examples/sample-cards.pdf |
| A4 sample | ../examples/sample-cards-a4.pdf |
| US Letter calibration | ../examples/printer-calibration-letter.pdf |
| A4 calibration | ../examples/printer-calibration-a4.pdf |

The sample collection includes five cards covering
science, electronics, geography, and vocabulary.

These resources provide a consistent starting point
for testing and demonstrating CardPress.

Generated sample PDFs should be reviewed whenever
significant changes are made to the rendering engine.

## Physical Printer Testing

Physical printer testing is required to evaluate actual
output quality.

Follow the procedures in:

- [Printing guide](PRINTING.md)
- [Printer calibration guide](PRINTER_CALIBRATION.md)

Begin with ordinary paper before testing cardstock.

### Printer Calibration

- [ ] Select the correct paper size.
- [ ] Print at actual size or 100 percent.
- [ ] Verify printable margins.
- [ ] Measure horizontal reference bars.
- [ ] Verify vertical dimensions independently.
- [ ] Verify long-edge duplex orientation.
- [ ] Compare front and back alignment targets.
- [ ] Calculate alignment corrections if needed.

### Physical Flashcard Acceptance

- [ ] Print the sample flashcard document.
- [ ] Verify question and answer correspondence.
- [ ] Verify reading orientation.
- [ ] Verify landscape card placement.
- [ ] Verify rotated card placement.
- [ ] Verify cutting guide visibility.
- [ ] Verify text readability.
- [ ] Cut representative cards.
- [ ] Measure finished card dimensions.
- [ ] Repeat using the intended cardstock.
- [ ] Record printer settings and observed limitations.

### Additional Physical Tests

Where practical, test:

- Four-card and five-card layouts.
- Automatic and manual duplex printing.
- Ordinary printer paper.
- Multiple supported cardstock weights.
- White and colored cardstock.
- Color and monochrome printing.
- Crop marks and full cutting lines.
- Multiple consecutive printed sheets.
- Partially filled sheets.
- Back-page alignment corrections.

Successful results on one printer should not be assumed
to establish compatibility with every printer.

## Planned Collection Management Tests

The following test areas apply to future application
functionality.

### Collection Discovery

- [ ] Create a new collection.
- [ ] Open an existing collection.
- [ ] Switch between collections.
- [ ] Recursively discover Markdown source files.
- [ ] Handle nested source directories.
- [ ] Exclude output and backup directories.
- [ ] Handle paths containing spaces.
- [ ] Handle supported Unicode filenames.
- [ ] Move a collection between computers.
- [ ] Report missing or invalid configuration.

### Automatic Card Registration

- [ ] Discover unregistered cards.
- [ ] Assign sequential identifiers.
- [ ] Assign identifiers across multiple categories.
- [ ] Consider identifiers in all source files.
- [ ] Consider previously allocated registry identifiers.
- [ ] Prevent identifier reuse.
- [ ] Preserve previously assigned identifiers.
- [ ] Preserve identifiers after category reassignment.
- [ ] Preview proposed changes.
- [ ] Cancel registration without modifying files.
- [ ] Create source file backups.
- [ ] Recover from interrupted registration.
- [ ] Detect missing or corrupted registry state.

### Duplicate Detection

- [ ] Detect duplicate identifiers.
- [ ] Detect identical questions.
- [ ] Detect normalized question matches.
- [ ] Compare alternative question wording.
- [ ] Identify similar questions.
- [ ] Identify substantially similar answers.
- [ ] Preserve intentional differences.
- [ ] Report potential duplicates without deleting content.

### Revision Tracking

- [ ] Detect modified questions.
- [ ] Detect modified answers.
- [ ] Detect modified alternative wording.
- [ ] Ignore insignificant formatting changes where appropriate.
- [ ] Preserve permanent identifiers.
- [ ] Increment revisions according to documented rules.
- [ ] Identify cards requiring replacement.
- [ ] Detect relevant presentation changes.

### Incremental Printing

- [ ] Identify newly registered cards.
- [ ] Identify previously unprinted cards.
- [ ] Identify modified cards.
- [ ] Generate pending cards only.
- [ ] Create a print batch record.
- [ ] Distinguish PDF generation from confirmed printing.
- [ ] Confirm printing of specific card revisions.
- [ ] Preserve pending status after canceled printing.
- [ ] Handle cards modified after PDF generation.
- [ ] Maintain print history.

## User Data Protection Tests

Operations modifying source files or persistent application
state require additional testing.

Test scenarios should include:

- Read-only files.
- Read-only directories.
- Invalid configuration.
- Missing registry files.
- Corrupted registry files.
- Interrupted writes.
- Insufficient storage space.
- Concurrent application access.
- Existing output files.
- User cancellation.

Tests should verify that failures do not silently destroy,
overwrite, or corrupt existing card content.

Operations involving multiple files should account for
partial completion and recovery.

Backup creation and restoration should both be tested.

## Import and Export Testing

Future import and export integrations should verify:

- Supported input formats.
- Invalid or incomplete input.
- Unicode content.
- Category mapping.
- Tag preservation.
- Duplicate handling.
- Permanent identifier preservation.
- Source attribution.
- License metadata.
- Unsupported field reporting.
- Round-trip conversion where practical.

Round-trip testing should export a collection and import
the resulting representation to verify that significant
content and metadata are preserved.

## Optional AI Integration Testing

Future AI integrations must remain optional.

Testing should verify:

- Normal operation without AI dependencies.
- Normal operation without network access.
- Handling of unavailable local models.
- Handling of unavailable external services.
- Explicit authorization before external content processing.
- Appropriate handling of timeouts and errors.
- Preservation of existing user content.

Automated tests should not require paid API access or
transmit private collection content.

Mock services and neutral test fixtures should be used
where practical.

## Cross-Platform Continuous Integration

GitHub Actions is intended to provide automated regression
testing across supported operating systems.

The proposed initial test matrix is:

| Operating system | Python versions |
|---|---|
| Windows | 3.11, 3.12, 3.13, 3.14 |
| Linux | 3.11, 3.12, 3.13, 3.14 |
| macOS | 3.11, 3.12, 3.13, 3.14 |

The matrix may be adjusted according to dependency
compatibility and supported Python versions.

Continuous integration should:

1. Check out the repository.
2. Configure the selected Python version.
3. Install application dependencies.
4. Run automated regression tests.
5. Report test failures.

Cross-platform compatibility should be based on verified
test results rather than target platform declarations.

Continuous integration cannot replace physical printer
testing.

## Reporting Test Results

Test reports should include relevant information:

    CardPress version:
    Git commit:
    Operating system:
    Python version:
    Test type:
    Tests passed:
    Tests failed:
    Tests skipped:
    Observed issues:
    Additional notes:

For physical printer testing, include the calibration
record described in PRINTER_CALIBRATION.md.

Do not include confidential content, private filesystem
paths, credentials, or other unnecessary personal data
in public test reports.

## Release Readiness Checklist

Before preparing a release:

- [ ] Automated regression tests pass.
- [ ] Relevant cross-platform tests pass.
- [ ] Public sample content parses successfully.
- [ ] Sample PDFs generate successfully.
- [ ] Generated PDF dimensions are verified.
- [ ] Generated PDFs are visually inspected.
- [ ] Relevant physical printer tests are completed.
- [ ] Existing card content remains compatible.
- [ ] User data modification procedures are tested.
- [ ] Installation instructions are verified.
- [ ] Documentation reflects implemented functionality.
- [ ] Known limitations are documented.
- [ ] CHANGELOG.md is updated.
- [ ] Public repository contents are reviewed for private data.
- [ ] Release version and Git tag are prepared.

Release criteria should reflect the functionality actually
included in the release.

Planned features do not need to be completed before
releasing a smaller, useful application increment.

## Related Documentation

- [Project overview](../README.md)
- [Contribution guidelines](../CONTRIBUTING.md)
- [Development roadmap](../ROADMAP.md)
- [Architecture and design](DESIGN.md)
- [Markdown content format](MARKDOWN_FORMAT.md)
- [Printing guide](PRINTING.md)
- [Printer calibration guide](PRINTER_CALIBRATION.md)
