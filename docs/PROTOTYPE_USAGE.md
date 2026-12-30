# CardPress Prototype Usage Guide

## Overview

The initial CardPress prototype provides command-line tools
for generating double-sided physical flashcards from
Markdown source files.

This guide describes the current application rather than
planned functionality.

The prototype supports:

- Markdown-based flashcard content.
- YAML category configuration.
- Manually assigned card identifiers.
- Alternative question wording.
- Individual card and category selection.
- Four-card and five-card US Letter layouts.
- Exact 3x5-inch physical card dimensions.
- Double-sided PDF generation.
- Category-based sheet grouping.
- Configurable category indicators.
- Configurable cutting guides.
- Duplex alignment corrections.
- Content validation and overflow detection.
- Printer calibration PDF generation.

The interactive menu system, automatic card registration,
and native A4 generation are planned enhancements.

## System Requirements

- Python 3.11 or later.
- ReportLab.
- PyYAML.
- A PDF viewer for reviewing and printing documents.

Target operating systems include Windows, Linux, and macOS.

No database server, external AI service, online account,
or subscription is required.

An internet connection may be required for downloading
the application and installing dependencies.

## Installation

Clone or download the CardPress repository.

Open a terminal or command prompt and navigate to the
repository directory.

### Create a Virtual Environment

    python -m venv .venv

On systems where Python is available as python3:

    python3 -m venv .venv

### Activate the Virtual Environment

Windows Command Prompt:

    .venv\Scripts\activate.bat

Windows PowerShell:

    .venv\Scripts\Activate.ps1

Linux and macOS:

    source .venv/bin/activate

If PowerShell restricts script execution, use Command
Prompt or invoke the virtual environment's Python
executable directly.

### Install Dependencies

    python -m pip install -r requirements.txt

### Verify Installation

    python cardpress.py --help

This displays the available command-line options.

## Quick Start

Generate the public sample flashcard collection:

    python cardpress.py examples/sample.md --categories categories.example.yaml -o output/sample.pdf

Expected output:

    5 cards, 1 sheets, 2 PDF pages: output/sample.pdf

The output directory is created automatically if it
does not already exist.

Open the generated PDF using your preferred PDF viewer.

CardPress does not automatically send documents to
a printer.

## Printing Settings

Use the following settings when printing generated PDFs:

| Setting | Recommended value |
|---|---|
| Paper size | US Letter |
| Orientation | Portrait |
| Scaling | Actual size / 100% |
| Double-sided printing | Enabled |
| Duplex orientation | Flip on long edge |
| Pages per sheet | One |

Disable fit-to-page scaling.

Begin with ordinary paper before using cardstock.

Verify card dimensions and duplex alignment before
printing larger collections.

See the [Printing Guide](PRINTING.md) for additional
printing and cutting instructions.

## Command-Line Syntax

The general command structure is:

    python cardpress.py DECK [OPTIONS]

DECK is the path to a Markdown flashcard file.

The deck argument is not required when generating a
standalone printer calibration document.

### Available Options

| Option | Description | Default |
|---|---|---|
| -h, --help | Display command-line help | |
| --categories PATH | Category configuration file | categories.yaml |
| -o, --output PATH | Output PDF filename | cards.pdf |
| --layout 4 | Four-card layout | |
| --layout 5 | Five-card layout | Yes |
| --group-by-category | Separate categories onto different sheets | Disabled |
| --category PREFIX | Select a category; repeatable | All categories |
| --cards ID [ID ...] | Select individual cards | All cards |
| --indicator color | Colored category indicator | Yes |
| --indicator mono | Grayscale category indicator | |
| --indicator none | No category dot | |
| --crop-marks ticks | Short cutting marks | Yes |
| --crop-marks lines | Full cutting lines | |
| --crop-marks none | No cutting guides | |
| --back-x INCHES | Horizontal back-page correction | 0 |
| --back-y INCHES | Vertical back-page correction | 0 |
| --calibrate | Generate a calibration PDF | Disabled |
| --validate | Validate content without retaining a PDF | Disabled |

Options may be combined where appropriate.

Use the application's --help option to verify the
available options for the installed version.

## Validating Flashcard Content

Validate a Markdown deck before generating printable cards:

    python cardpress.py examples/sample.md --categories categories.example.yaml --validate

Expected output:

    Validated 5 cards. No PDF saved.

Validation checks include:

- Card identifier format.
- Duplicate card identifiers.
- Required question and answer sections.
- Recognized category prefixes.
- Category name consistency.
- Supported metadata fields.
- Answer and alternative question formatting.
- Printable content length and overflow.

Validation includes temporary PDF rendering to detect
content that does not fit within the available card area.

The prototype does not verify factual accuracy or
detect semantically duplicated questions.

## Selecting a Card Layout

### Five-Card Layout

The default layout produces up to five cards per sheet:

    python cardpress.py examples/sample.md --categories categories.example.yaml --layout 5 -o output/five-card.pdf

This layout combines three landscape cards and two
rotated cards.

It provides efficient paper utilization but requires
relatively narrow horizontal printer margins.

### Four-Card Layout

    python cardpress.py examples/sample.md --categories categories.example.yaml --layout 4 -o output/four-card.pdf

The four-card layout provides greater horizontal
clearance and simpler cutting arrangements.

The five-card sample collection requires two physical
sheets when using this layout.

## Selecting Cards by Category

Use the category prefix defined in the YAML configuration.

Select Electronics:

    python cardpress.py examples/sample.md --categories categories.example.yaml --category ELE -o output/electronics.pdf

Select multiple categories by repeating the option:

    python cardpress.py examples/sample.md --categories categories.example.yaml --category ELE --category SCI -o output/technical.pdf

The sample collection uses these category prefixes:

| Category | Prefix |
|---|---|
| Science | SCI |
| Electronics | ELE |
| Geography | GEO |
| Vocabulary | VOC |

Unknown category prefixes produce an error.

## Selecting Individual Cards

Select cards using their permanent identifiers:

    python cardpress.py examples/sample.md --categories categories.example.yaml --cards ELE-001 ELE-002 -o output/selected.pdf

Separate card identifiers with spaces.

Unknown identifiers produce an error.

The order of identifiers supplied on the command line
does not change their original source order.

Category and individual card selection may be combined.

When combined, requested card identifiers must exist
within the selected categories.

## Grouping Cards by Category

Use category grouping when printing on different
colors of cardstock:

    python cardpress.py examples/sample.md --categories categories.example.yaml --group-by-category -o output/grouped.pdf

Each physical sheet contains cards from only one category.

Categories are processed in configuration order.

Within each category, cards are sorted by subcategory
and numeric card identifier.

The public sample contains four categories.

Grouping the five sample cards produces:

- Five cards.
- Four physical sheets.
- Eight PDF pages.

The prototype generates one PDF containing all grouped
sheets.

To generate separate PDFs for different cardstock colors,
run CardPress separately for each category.

## Category Indicators

### Color Indicators

    python cardpress.py examples/sample.md --categories categories.example.yaml --indicator color -o output/color.pdf

Category colors are defined in the YAML configuration.

### Monochrome Indicators

    python cardpress.py examples/sample.md --categories categories.example.yaml --indicator mono -o output/mono.pdf

Indicator dots use a grayscale color.

Category names and identifiers remain visible.

### Disable Indicators

    python cardpress.py examples/sample.md --categories categories.example.yaml --indicator none -o output/no-indicators.pdf

This removes category dots but preserves printed category
information.

This option may be useful when printing on colored
cardstock.

## Cutting Guides

### Crop Marks

    python cardpress.py examples/sample.md --categories categories.example.yaml --crop-marks ticks -o output/crop-marks.pdf

### Full Cutting Lines

    python cardpress.py examples/sample.md --categories categories.example.yaml --crop-marks lines -o output/cutting-lines.pdf

### No Cutting Guides

    python cardpress.py examples/sample.md --categories categories.example.yaml --crop-marks none -o output/no-guides.pdf

Cutting guides appear on the front pages.

Use the front-side guides as the primary physical
cutting reference.

## Printer Calibration

Generate a standalone US Letter calibration PDF:

    python cardpress.py --calibrate -o output/calibration.pdf

No Markdown source file or category configuration
is required.

The generated document contains two pages intended
to be printed on opposite sides of one physical sheet.

Pre-generated calibration documents are also available:

- [US Letter calibration PDF](../examples/printer-calibration-letter.pdf)
- [A4 calibration PDF](../examples/printer-calibration-a4.pdf)

See the [Printer Calibration Guide](PRINTER_CALIBRATION.md)
for detailed measurement procedures.

## Duplex Alignment Corrections

Use the following options to reposition back-page content:

    --back-x INCHES
    --back-y INCHES

Positive horizontal values move the back content right.

Positive vertical values move the back content up.

Negative values move the content in the opposite direction.

Example:

    python cardpress.py examples/sample.md --categories categories.example.yaml --back-x -0.04 --back-y 0.02 -o output/corrected.pdf

This moves the back-page content approximately:

- 1.016 mm left.
- 0.508 mm up.

Corrections do not change the intended card dimensions.

They cannot compensate for scaling errors, incorrect
duplex orientation, or inconsistent paper movement.

Correction parameters apply to generated flashcard
content rather than standalone calibration documents.

## Creating a Category Configuration

The repository provides:

    categories.example.yaml

Copy this file into your collection directory and
customize it as needed.

Example configuration:

```yaml
categories:
  SCI:
    name: Science
    color: '#4472C4'

  ELE:
    name: Electronics
    color: '#548235'

  NET:
    name: Networking
    color: '#7030A0'
```

Each category requires:

- A unique uppercase prefix beginning with a letter.
- A category name.
- A six-digit hexadecimal RGB color.

The prototype resolves categories using the prefix
of each card identifier.

If Category metadata is included, it must match
the configured category name.

Changing a card's category independently of its
identifier prefix is not currently supported.

## Creating a Flashcard Deck

Create a Markdown file containing registered cards.

Example:

```markdown
# NET-001

Category: Networking
Subcategory: Fundamentals
Revision: 1

## Question

What is the purpose of DNS?

## Alternatives

- Why do networks use the Domain Name System?

## Answer

- Resolves domain names to resource records.
- Commonly maps hostnames to IP addresses.
- Uses a distributed hierarchical system.

---
```

Each card must have a unique identifier.

The prototype supports the following metadata:

- Category.
- Subcategory.
- Revision.

Category is recommended explicitly but can be inferred
from the identifier prefix.

Subcategory is optional.

Revision defaults to 1 when omitted.

Answers and alternative questions should use individual
Markdown bullet lines.

Basic inline bold and italic formatting is supported.

Extended metadata such as Tags, Author, Source, Created,
and License is planned but not supported by the initial
prototype parser.

See the [Markdown Content Format](MARKDOWN_FORMAT.md)
for additional authoring guidance and a reusable prompt
for ChatGPT and other AI assistants.

## Working with Private Collections

Private collections should remain outside the public
CardPress repository.

Example directory structure:

    my-flashcards/
      categories.yaml
      fundamentals.md
      advanced-topics.md
      output/

Specify the appropriate paths when running CardPress:

    python cardpress.py "/path/to/my-flashcards/fundamentals.md" --categories "/path/to/my-flashcards/categories.yaml" -o "/path/to/my-flashcards/output/fundamentals.pdf"

Replace the illustrative paths with actual paths
appropriate to your operating system.

Use quotation marks around paths containing spaces.

The prototype reads Markdown and category configuration
files without modifying them.

Existing output PDF files may be overwritten.

Choose output filenames carefully when preserving
previously generated documents.

## Using A4 Paper

Pre-generated A4 documents are available:

- [A4 sample flashcards](../examples/sample-cards-a4.pdf)
- [A4 calibration PDF](../examples/printer-calibration-a4.pdf)

These documents can be printed without installing CardPress.

The initial Python prototype generates US Letter PDFs only.

Do not scale generated US Letter PDFs to fit A4 paper.

Native A4 generation is planned for a future release.

## Troubleshooting

### Python Command Not Found

Verify that Python is installed:

    python --version

Or:

    python3 --version

On Windows, the Python launcher may also be available:

    py -3 --version

### Missing Dependencies

Activate the virtual environment and run:

    python -m pip install -r requirements.txt

### Category Configuration Not Found

Specify the example configuration:

    --categories categories.example.yaml

For personal collections, specify the path to the
customized category configuration.

### Unknown Category Prefix

Verify that the identifier prefix exists in the YAML
category configuration.

For example, ELE-001 requires an ELE category definition.

### Category Name Does Not Match

Verify that the Markdown Category field matches
the configured category name.

### Duplicate Card Identifier

Ensure that each card has a unique identifier within
the source Markdown file.

Collection-wide duplicate detection and automatic
identifier assignment are planned enhancements.

### Invalid Metadata

Use only metadata supported by the installed version.

Remove unsupported extended metadata from decks
intended for the initial prototype.

### Question or Answer Overflow

Reduce the amount of content on the affected card.

Possible solutions:

- Shorten the question.
- Remove unnecessary alternative wording.
- Shorten answer bullets.
- Divide complex material into multiple cards.

The application reports overflow rather than silently
truncating card content.

### No Cards Selected

Verify the selected category prefixes and card identifiers.

The selected filters must match existing cards.

### Incorrect Printed Dimensions

Verify actual-size printing and the selected paper size.

Disable automatic scaling.

Use the calibration document to measure physical
printing accuracy.

### Incorrect Duplex Alignment

Verify portrait orientation and long-edge duplex printing.

Measure the calibration targets before applying
back-page corrections.

### Cannot Save Output PDF

Verify that the destination directory is writable.

An open PDF viewer may prevent an existing document
from being overwritten.

Try closing the viewer or selecting another filename.

## Exit Codes

| Code | Meaning |
|---|---|
| 0 | Successful operation |
| 2 | Handled argument, validation, configuration, or file error |

Unexpected runtime failures may produce other
nonzero exit codes.

Exit codes may be useful in scripts and automated
workflows.

## Running Automated Tests

From the repository root, run:

    python -m unittest discover -s tests -v

The initial regression tests cover:

- Markdown parsing.
- Card layout geometry.
- Category grouping.
- Missing category configuration.
- Duplicate card identifiers.
- PDF generation.

GitHub Actions provides automated testing across
multiple Python versions and operating systems.

See the [Testing Guide](TESTING.md) for additional details.

Automated testing does not replace physical printer
acceptance testing.

## Current Limitations

The initial prototype does not yet provide:

- Interactive numbered menus.
- First-run configuration wizard.
- Automatic card identifier assignment.
- Multiple collection management.
- Recursive Markdown directory scanning.
- Cross-file identifier validation.
- Automatic revision tracking.
- Incremental printing.
- Persistent print history.
- Saved printer profiles.
- Native A4 PDF generation.
- Automatic generation of separate category PDFs.
- Tag-based selection.
- Extended source metadata.
- Semantic duplicate detection.
- External flashcard importers.
- Web or mobile learning interfaces.

These capabilities are planned or under consideration.

See the [Development Roadmap](../ROADMAP.md).

## Related Documentation

- [Project overview](../README.md)
- [Markdown content format](MARKDOWN_FORMAT.md)
- [Printing guide](PRINTING.md)
- [Printer calibration guide](PRINTER_CALIBRATION.md)
- [Testing guide](TESTING.md)
- [Architecture and design](DESIGN.md)
- [Development roadmap](../ROADMAP.md)
- [Changelog](../CHANGELOG.md)
