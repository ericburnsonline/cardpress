# CardPress

[![CardPress Tests](https://github.com/ericburnsonline/cardpress/actions/workflows/tests.yml/badge.svg)](https://github.com/ericburnsonline/cardpress/actions/workflows/tests.yml)

**From Markdown to physical flashcards.**

CardPress is an open-source, local-first flashcard publishing
tool that turns Markdown question-and-answer content into
precisely formatted, double-sided index cards.

Create your own study material, keep it in portable plain-text
files, and print it on standard cardstock using a regular
printer and paper cutter.

CardPress is intended for:

- General education and memorization.
- Language learning.
- Technical training.
- Professional development.
- Certification preparation.
- Employee training and enablement.
- Personal reference material.

No account, subscription, or online service is required for
normal operation.

## Project Status

**Early development: v0.1.0 prototype.**

The PDF generator is functional. The next major milestone,
v0.2.0, will introduce numbered terminal menus, collection
management, and automatic card identifier assignment.

The initial prototype has passed six automated regression
tests under Python 3.13 on Linux.

GitHub Actions is configured to test Python 3.11 through
3.14 across Windows, Linux, and macOS, providing 12
automated testing environments.

See the repository's Actions tab for current test results.

Physical printer acceptance testing remains outstanding.

See the [Development Roadmap](ROADMAP.md) for planned
features and development priorities.

## Features

### Available in the Prototype

- Markdown question-and-answer decks.
- Optional alternative question wording.
- Configurable YAML category definitions.
- Permanent, manually assigned card identifiers.
- Exact 3 × 5 inch physical card dimensions.
- Four-card and five-card US Letter layouts.
- Double-sided PDF generation.
- Individual card and category selection.
- Category-based sheet grouping.
- Colored and monochrome category indicators.
- Optional colored cardstock organization.
- Crop marks and full cutting lines.
- Adjustable back-page alignment corrections.
- Markdown content validation.
- Printable content overflow detection.
- Standalone printer calibration PDF generation.

### Planned Enhancements

- Numbered terminal menus.
- Guided first-run configuration.
- Multiple portable collections.
- Recursive Markdown file discovery.
- Automatic permanent card identifier assignment.
- Duplicate question detection.
- Revision tracking.
- Incremental printing.
- Persistent print history.
- Saved printer profiles.
- Native A4 PDF generation.
- Categories, subcategories, and flexible tags.
- Public educational card collections.
- CSV, TSV, JSON, and Anki interoperability.
- Optional semantic similarity detection.
- Curated learning paths.
- Browser-based and mobile-friendly learning tools.

AI integrations will remain optional.

## Try the Printable Examples

No application installation is required to try these
printable PDFs.

| Resource | US Letter | A4 |
|---|---|---|
| Five sample flashcards | [PDF](examples/sample-cards.pdf) | [PDF](examples/sample-cards-a4.pdf) |
| Printer calibration | [PDF](examples/printer-calibration-letter.pdf) | [PDF](examples/printer-calibration-a4.pdf) |

The [sample Markdown deck](examples/sample.md) contains
the source content used to generate the sample cards.

### Recommended Printer Settings

| Setting | Recommended value |
|---|---|
| Paper size | Match the PDF |
| Orientation | Portrait |
| Scaling | Actual size / 100% |
| Double-sided printing | Enabled |
| Duplex orientation | Flip on long edge |
| Pages per sheet | One |

Print on ordinary paper first.

Disable fit-to-page scaling and verify the physical
card dimensions before printing on cardstock.

Confirm that your printer supports your selected
cardstock weight and duplex settings.

The current Python generator produces US Letter PDFs.
Native A4 generation is planned. The pre-generated A4
examples can be printed now.

Do not scale US Letter PDFs to fit A4 paper or
A4 PDFs to fit US Letter paper.

Additional information:

- [Printing Guide](docs/PRINTING.md)
- [Printer Calibration Guide](docs/PRINTER_CALIBRATION.md)

## Getting Started

### Requirements

- Python 3.11 or later.
- ReportLab.
- PyYAML.
- A PDF viewer for reviewing and printing documents.

Target operating systems include Windows, Linux, and macOS.

### Installation

Clone or download the repository and open a terminal
in the project directory.

Create a Python virtual environment:

```sh
python -m venv .venv
```

On Linux or macOS, use python3 instead of python
if necessary.

Activate the virtual environment using the appropriate
command for your operating system.

| Platform | Command |
|---|---|
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Linux / macOS | `source .venv/bin/activate` |

If PowerShell restricts script execution, use Command
Prompt or invoke the virtual environment's Python
executable directly.

Install the required dependencies:

```sh
python -m pip install -r requirements.txt
```

Display the available application options:

```sh
python cardpress.py --help
```

### Generate Your First Flashcards

Generate the public sample collection:

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml -o output/sample.pdf
```

Open the generated PDF using your preferred PDF viewer.

CardPress generates printable PDF documents rather than
directly controlling printer hardware.

See the [Prototype Usage Guide](docs/PROTOTYPE_USAGE.md)
for detailed installation and application instructions.

## Markdown Card Format

CardPress uses a structured Markdown format that is
easy to read, edit, generate, and maintain.

Example:

```markdown
# ELE-001

Category: Electronics
Subcategory: Fundamentals
Revision: 1

## Question

What is Ohm's law?

## Alternatives

- How are voltage, current and resistance related?

## Answer

- V = I × R
- V: voltage (volts)
- I: current (amperes)
- R: resistance (ohms)

---
```

Multiple cards may be stored within one Markdown file.

The initial prototype requires manually assigned,
unique card identifiers.

Automatic identifier assignment is planned for the
next major development milestone.

Questions and answers remain in portable plain-text
files rather than being locked inside a proprietary
application or database.

See the [Markdown Content Format](docs/MARKDOWN_FORMAT.md)
for supported syntax, examples, and authoring guidelines.

## Creating Cards with ChatGPT and Other AI Assistants

CardPress content can be created manually or generated
using an AI assistant.

The Markdown content specification includes a reusable
prompt for generating CardPress-compatible flashcards.

The prompt can assist with:

- Creating educational collections.
- Generating cards from technical notes.
- Organizing professional training material.
- Creating alternative question wording.
- Converting existing educational content.
- Identifying potential duplicate questions.
- Suggesting categories and subcategories.

See the [Reusable CardPress Content Generation Prompt](docs/MARKDOWN_FORMAT.md#reusable-cardpress-content-generation-prompt).

Review AI-generated content for accuracy, licensing,
and appropriate physical card length before printing
or publishing it.

CardPress itself does not require an AI service,
external API key, or online account.

## Category Configuration

Categories are maintained in a separate YAML file.

Example:

```yaml
categories:
  SCI:
    name: Science
    color: '#4472C4'

  ELE:
    name: Electronics
    color: '#548235'

  GEO:
    name: Geography
    color: '#BF9000'

  VOC:
    name: Vocabulary
    color: '#C65911'
```

The repository includes an
[example category configuration](categories.example.yaml).

For personal collections, copy the example configuration
to a user-controlled directory outside the application
repository and customize it as needed.

Categories can be used to organize cards, select cards
for printing, and distinguish physical card groups
using printed indicators or colored cardstock.

## Additional Usage Examples

### Validate a Markdown Deck

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --validate
```

### Generate a Four-Card Layout

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --layout 4 -o output/four-card.pdf
```

### Generate Cards from One Category

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --category ELE -o output/electronics.pdf
```

### Select Individual Cards

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --cards ELE-001 ELE-002 -o output/selected.pdf
```

### Group Cards by Category

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --group-by-category -o output/grouped.pdf
```

### Generate Cards for Colored Cardstock

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --category ELE --indicator none -o output/electronics.pdf
```

### Generate a Printer Calibration Document

```sh
python cardpress.py --calibrate -o output/calibration.pdf
```

See the [Prototype Usage Guide](docs/PROTOTYPE_USAGE.md)
for additional options, alignment corrections, and
troubleshooting instructions.

## Printer Calibration

Printer calibration is an important part of CardPress.

Different printers and paper types may produce different
printable margins, scaling, and duplex alignment.

CardPress provides calibration resources to help users
evaluate:

- Printable margins.
- Physical printing accuracy.
- Front and back alignment.
- Duplex orientation.
- Cutting guide visibility.
- Compatible card layouts.
- Required alignment corrections.

The five-card layout provides efficient paper utilization,
while the four-card layout offers greater horizontal
printer clearance.

Saved printer profiles and guided calibration menus
are planned for future releases.

See the [Printer Calibration Guide](docs/PRINTER_CALIBRATION.md).

## Public Educational Collections

CardPress is intended to support independently maintained
public educational collections.

A proposed companion repository, cardpress-decks,
will provide reusable educational content separate
from the CardPress application.

Potential subject areas include:

- Sales and Sales Engineering.
- Artificial intelligence.
- Solution architecture.
- Observability.
- Cybersecurity.
- Networking.
- Electronics.
- Raspberry Pi and IoT.
- Linux and system administration.
- Science and mathematics.
- Business and leadership.
- Language learning.
- General knowledge.

Educational collections may eventually support flexible
tags and curated learning paths spanning multiple
subject areas.

Cards should have one canonical source location rather
than being duplicated across overlapping collections.

The primary CardPress repository will retain a small
set of educational examples for demonstration and
regression testing.

Public educational collections may use content licenses
that differ from the CardPress software license.

## Future Digital Learning Applications

Although the initial focus is physical flashcard
publishing, CardPress is designed around portable
educational content.

The same Markdown-based content may eventually support:

- Browser-based flashcard practice.
- Mobile-friendly learning applications.
- Offline practice.
- Spaced repetition.
- Randomized card selection.
- Learning progress tracking.
- Curated learning paths.
- Third-party educational applications.

Future applications may be developed in separate
repositories while sharing the CardPress content
specification.

No particular web or mobile development framework
has been selected.

## Design Principles

### Local-First

Normal application operation does not require cloud
services, external AI APIs, or online accounts.

### Portable Content

Markdown remains the human-readable source of truth.

Educational content should remain accessible independently
of the applications that create or consume it.

### Physical Printing First

Accurate card dimensions, usable margins, duplex
alignment, and readable content are core priorities.

### Separation of Concerns

Content management, validation, rendering, and user
interfaces should remain independent where practical.

### Cross-Platform Compatibility

CardPress aims to use a shared Python codebase across
Windows, Linux, and macOS.

Platform-specific functionality should be isolated
where necessary.

### Privacy and User Ownership

Private collections should remain outside public
application repositories.

Users should retain control of their educational
content, application state, and generated documents.

Optional external integrations must not become
requirements for core functionality.

## Documentation

| Document | Description |
|---|---|
| [Roadmap](ROADMAP.md) | Development priorities and future direction |
| [Changelog](CHANGELOG.md) | Completed changes and release history |
| [Prototype Usage](docs/PROTOTYPE_USAGE.md) | Installation and command-line usage |
| [Markdown Format](docs/MARKDOWN_FORMAT.md) | Content specification and reusable AI prompt |
| [Printing Guide](docs/PRINTING.md) | Paper, cardstock, layouts, duplex printing, and cutting |
| [Printer Calibration](docs/PRINTER_CALIBRATION.md) | Printer measurements and alignment corrections |
| [Architecture and Design](docs/DESIGN.md) | Technical design and architectural direction |
| [Testing Guide](docs/TESTING.md) | Automated and physical testing procedures |
| [Contributing](CONTRIBUTING.md) | Contribution and development guidelines |

## Development and Testing

CardPress uses Python's built-in unittest framework
for automated regression testing.

Run the automated tests from the repository root:

```sh
python -m unittest discover -s tests -v
```

GitHub Actions provides continuous integration across
the following target environments:

| Operating System | Python Versions |
|---|---|
| Windows | 3.11, 3.12, 3.13, 3.14 |
| Linux | 3.11, 3.12, 3.13, 3.14 |
| macOS | 3.11, 3.12, 3.13, 3.14 |

Automated testing includes:

- Markdown content parsing.
- Card layout geometry.
- Category grouping.
- Configuration error handling.
- Duplicate identifier detection.
- PDF generation.
- Command-line sample validation.
- Printer calibration PDF generation.

Automated tests do not replace physical printer
acceptance testing.

See the [Testing Guide](docs/TESTING.md) for additional
information.

## Contributing

Contributions are welcome from developers, educators,
technical professionals, and other users.

Useful contributions include:

- Bug reports.
- Feature suggestions.
- Documentation improvements.
- Printer compatibility testing.
- Cross-platform testing.
- Educational sample content.
- Content import and export utilities.
- Automated regression tests.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution
guidelines.

## License

CardPress application source code is distributed under
the [MIT License](LICENSE).

Third-party educational content may have separate
licensing and attribution requirements.

Users are responsible for ensuring that imported or
redistributed educational material complies with
applicable content licenses.
