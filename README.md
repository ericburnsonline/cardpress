# CardPress

**From Markdown to physical flashcards.**

CardPress is an open-source, local-first flashcard publishing tool that turns Markdown question-and-answer content into precisely formatted, double-sided index cards. Create your own study material, keep it in portable plain-text files, and print it on standard cardstock using a regular printer and paper cutter.

CardPress is intended for general memorization, education, language learning, technical training, professional certifications, and personal reference material. No account or online service is required for normal use.

## Project status

**Early development — v0.1.0 prototype.** The PDF generator is functional. The next milestone, v0.2.0, will introduce a numbered terminal menu, collection management, and automatic card IDs. See the [roadmap](ROADMAP.md).

Windows, Linux, and macOS are target platforms. The current prototype has passed six automated tests under Python 3.13 on Linux; physical printer testing and cross-platform verification remain outstanding.

## Features

### Available in the prototype

- Markdown question-and-answer decks with optional alternative question wording.
- Separate YAML category configuration and colored, monochrome, or disabled category indicators.
- Exact 3 × 5 inch cards on US Letter (8.5 × 11 inch) paper, with four- or five-card layouts.
- Double-sided PDF output for long-edge duplex printing.
- Crop marks or full cutting lines; adjustable back-page alignment offsets.
- Selective output by category or card ID, and category-separated sheets for colored cardstock.
- Validation of card IDs, required fields, categories, and printable content fit.
- Standalone printer calibration PDF.

### Planned

- Numbered terminal menus and guided first-run setup.
- Portable collections containing multiple Markdown files, with permanent IDs assigned automatically.
- Revision tracking, duplicate-question warnings, and incremental printing.
- Saved printer profiles, A4 support, and improved Unicode typography.
- CSV, TSV, JSON and Anki interoperability; optional local semantic similarity detection.
- A future browser-based practice interface and mobile-friendly study tools.

## Try the printable examples

No installation is needed to try these PDFs:

| File | Purpose |
| --- | --- |
| [Printer calibration (US Letter)](docs/pdf/printer-calibration-letter.pdf) | Check printable margins, scale and duplex registration. |
| [Five sample flashcards](examples/sample-cards.pdf) | Print and cut a neutral educational sample deck. |
| [Sample Markdown deck](examples/sample.md) | See the source content used to create the cards. |

Print on ordinary paper first: US Letter, portrait, actual size (100%), double-sided, flip on long edge. Disable fit-to-page scaling. Confirm that your printer supports your chosen cardstock and duplex settings before printing on it.

See [printer calibration](docs/PRINTER_CALIBRATION.md) and [printing instructions](docs/PRINTING.md).

## Getting started

Python 3.11 or newer is the project target. The prototype uses ReportLab and PyYAML.

Clone or download the repository, then run from the project directory:

```sh
python -m venv .venv
```

Activate the environment using the command for your platform:

| Platform | Command |
| --- | --- |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Linux / macOS | `source .venv/bin/activate` |

On Linux or macOS, use `python3` instead of `python` if needed to create the environment. On Windows, the Python launcher (`py -3`) can also be used. If PowerShell activation is restricted, use Command Prompt or invoke the virtual environment's Python directly; do not weaken system security settings.

```sh
python -m pip install -r requirements.txt
```

Generate the public example deck using the supplied example configuration:

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml -o output/sample.pdf
```

For your own collection, copy `categories.example.yaml` to a user-controlled `categories.yaml` outside the repository and customize it. A missing category configuration produces setup instructions.

## Markdown card format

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

The prototype requires a unique card ID. Automatic assignment for cards written without IDs is planned for the next milestone. Questions and answers stay in Markdown rather than being locked inside a proprietary format.

See [Markdown format](docs/MARKDOWN_FORMAT.md) for the current supported syntax and planned additions.

## Generate cards

```sh
# Validate a deck without retaining a PDF
python cardpress.py examples/sample.md --categories categories.example.yaml --validate

# Print just one category on colored cardstock
python cardpress.py examples/sample.md --categories categories.example.yaml --category ELE --indicator none -o output/electronics.pdf

# Create a new calibration PDF
python cardpress.py --calibrate -o output/calibration.pdf
```

See the [prototype usage guide](docs/PROTOTYPE_USAGE.md) for additional options. PDF generation does not send a print job to your printer.

## Design principles

- **Local-first:** Normal operation requires no cloud service or AI API.
- **Portable content:** Markdown remains the human-readable source of truth.
- **Physical printing first:** Accurate sizing, usable margins, duplex alignment and readable cards matter.
- **Separation of concerns:** Content parsing, collection management and rendering should be independent of the user interface.
- **Cross-platform:** One shared Python codebase, with platform-specific behavior isolated where necessary.
- **Privacy:** Personal collections belong outside the application repository.

## Development

Run the automated tests:

```sh
python -m unittest discover -s tests -v
```

See [design notes](docs/DESIGN.md), [testing](docs/TESTING.md), [privacy](docs/PRIVACY.md), [contributing](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).

## License

[MIT](LICENSE). Third-party content imported into a collection may have its own license and attribution requirements.
