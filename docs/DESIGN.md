# CardPress Architecture and Design

## Purpose

This document describes the architectural direction, design
principles, and technical decisions for CardPress.

CardPress is a cross-platform, local-first flashcard management
and publishing application designed to support both physical
and future digital learning experiences.

The initial priority is reliable physical flashcard production
using standard printers, cardstock, and paper cutters.

This document describes the target architecture. Some features
are implemented in the initial prototype, while others represent
planned functionality.

See ROADMAP.md for development milestones and CHANGELOG.md for
completed changes.

## Design Objectives

- Maintain educational content in portable, human-readable files.
- Simplify the creation and maintenance of large card collections.
- Produce accurately sized double-sided physical flashcards.
- Support selective and incremental printing.
- Protect existing user content and card identities.
- Operate without mandatory online services.
- Support Windows, Linux, and macOS.
- Enable future import and export integrations.
- Support future desktop, web, and mobile interfaces.
- Avoid unnecessary dependencies and architectural complexity.

## Architectural Overview

CardPress separates content, application logic, presentation,
and persistent application state.

    Markdown Content     Category Configuration
            |                    |
            +---------+----------+
                      |
              CardPress Core
                      |
        +-------------+-------------+
        |             |             |
    Collection    Validation    Registration
    Management    and Search     and Registry
        |             |             |
        +-------------+-------------+
                      |
              Presentation Layer
                      |
        +-------------+-------------+
        |             |             |
       PDF          Web          Mobile
    Publishing    (Future)       (Future)

The core application should not depend on a particular user
interface or presentation mechanism.

Future applications should share a documented content format
rather than depend directly on Python implementation details.

## Technology Selection

| Component | Selected or proposed technology |
|---|---|
| Programming language | Python 3.11+ |
| Primary user interface | Numbered terminal menus |
| Content format | Markdown |
| Configuration format | YAML |
| Persistent application state | JSON |
| PDF generation | ReportLab |
| YAML processing | PyYAML |
| Filesystem operations | pathlib |
| Automated testing | unittest |
| Platform configuration paths | platformdirs |
| Cross-platform file locking | filelock |
| Future data interchange | JSON |

The initial application should remain lightweight.

Additional dependencies should be introduced only when they
provide sufficient functionality, portability, or reliability
to justify their inclusion.

AI libraries, graphical interfaces, and external integrations
should remain optional.

## Application Structure

The proposed Python package structure is:

    cardpress/
      __init__.py
      __main__.py
      cli.py
      menus.py
      collection.py
      markdown.py
      categories.py
      registry.py
      store.py
      validation.py
      similarity.py
      printing.py
      calibration.py
      reports.py
      platform_utils.py
      integrations/

Module responsibilities:

| Module | Responsibility |
|---|---|
| cli.py | Application entry point and initialization |
| menus.py | Terminal navigation and user interaction |
| collection.py | Collection discovery and management |
| markdown.py | Card parsing and serialization |
| categories.py | Category configuration and validation |
| registry.py | Permanent card identities and numbering |
| store.py | Persistent state, locking, and safe file updates |
| validation.py | Content and configuration validation |
| similarity.py | Duplicate and similarity detection |
| printing.py | PDF rendering and card placement |
| calibration.py | Printer calibration and alignment |
| reports.py | Collection statistics and reporting |
| platform_utils.py | Operating system-specific functionality |
| integrations/ | Import and export capabilities |

This structure is a target rather than a requirement to create
every module immediately.

Modules may be combined or divided as implementation evolves.

## User Interface

The primary application interface will use numbered terminal
menus implemented using standard Python functionality.

The interface should:

- Display the active collection.
- Display relevant collection statistics.
- Provide consistent headings.
- Support numbered selections.
- Use zero (0) for Back or Exit.
- Preserve terminal output for review.
- Validate user input.
- Provide clear confirmation prompts.
- Handle canceled operations gracefully.
- Remain usable without terminal color support.

The application should not require users to memorize command-line
arguments for routine operations.

Optional command-line arguments may be retained or introduced
for automation, batch processing, and advanced workflows.

Application logic should remain independent of menu functions.

## Collection Management

A collection is an independently maintained group of flashcards,
category definitions, configuration, and associated state.

Users may maintain multiple collections and switch between them
without restarting CardPress.

A typical collection directory may contain:

    my-collection/
      collection.yaml
      categories.yaml
      decks/
        fundamentals.md
        advanced-topics.md
        additional-topics.md
      output/
      backups/
      .cardpress/
        registry.json
        print-history.json

Collections should remain portable between computers and
operating systems.

Relative paths should be preferred within collection
configurations.

Markdown source files may contain cards belonging to multiple
categories.

The application should recursively scan the configured content
directory while excluding generated output, backups, and
application state.

Files do not need to be organized by category.

The location of a Markdown file should not determine the
identity or category of its cards.

## Collection Configuration

Collection configuration may include:

- Collection identifier.
- Collection display name.
- Description.
- Content format version.
- Collection version.
- Language.
- Author and attribution information.
- Content license.
- Markdown source directory.
- Category configuration location.
- Output directory.
- Registration preferences.
- Printing preferences.

An illustrative configuration:

    format_version: 1

    collection:
      id: electronics-fundamentals
      name: Electronics Fundamentals
      language: en
      version: 1.0.0

    paths:
      decks: decks/
      categories: categories.yaml
      output: output/

    printing:
      paper: letter
      layout: 5
      category_indicator: color
      crop_marks: ticks
      duplex: long_edge

The final configuration schema will be established during
implementation.

## Markdown Content Format

Markdown is the primary human-editable source of card content.

A registered card may contain:

    # ELE-001

    Category: Electronics
    Subcategory: Fundamentals
    Revision: 1
    Tags: voltage, current, resistance

    ## Question

    What is Ohm's law?

    ## Alternatives

    - How are voltage, current, and resistance related?

    ## Answer

    - V = I x R
    - Voltage equals current multiplied by resistance.
    - Applies to ohmic conductors under constant conditions.

    ---

The content format should support:

- Permanent card identifiers.
- Categories.
- Optional subcategories.
- Primary questions.
- Optional alternative questions.
- Concise answers.
- Optional tags.
- Revision information.
- Optional source attribution.
- Optional licensing information.
- Optional external identifiers.

The parser should preserve user-authored content and avoid
unnecessary formatting changes.

The detailed content specification will be maintained in
docs/MARKDOWN_FORMAT.md.

## Card Identity and Registration

Card identities are intended to remain permanent throughout
the lifecycle of a card.

The initial identifier format uses a category prefix followed
by a sequential number.

Examples:

    ELE-001
    ELE-002
    SCI-001
    NET-001

Users should not need to assign identifiers when authoring
new cards.

Unregistered cards may use a placeholder heading:

    # New Card

The registration process should:

1. Scan all configured Markdown source files.
2. Identify existing registered cards.
3. Validate existing identifiers and categories.
4. Locate unregistered cards.
5. Determine the next available identifier.
6. Check for potential duplicate content.
7. Preview proposed assignments.
8. Request user confirmation.
9. Back up affected source files.
10. Assign identifiers and update persistent state.
11. Report the registration results.

Registration should be repeatable without assigning new
identifiers to previously registered cards.

## Numbering Registry

A persistent registry should track identifiers assigned within
each collection.

An illustrative registry:

    {
      "schema_version": 1,
      "last_assigned_id": {
        "ELE": 42,
        "SCI": 18,
        "NET": 27
      }
    }

When allocating identifiers, the application should consider
both existing source files and the persistent registry.

The highest previously allocated number should be retained
even when a card is deleted or archived.

Identifiers should never be intentionally reused.

Missing or corrupted registry files should trigger validation
and recovery procedures rather than silently resetting the
numbering sequence.

Existing Markdown files can help reconstruct registry state,
but they cannot necessarily recover identifiers belonging to
previously deleted cards.

Registry backups are therefore important.

## Identity Across Collections

Card identifiers should be unique within their collection.

Applications referencing cards across multiple collections
should use both the collection identifier and card identifier.

For example:

    electronics-fundamentals:ELE-001

This provides a stable reference for future digital learning
applications and curated learning paths.

Moving a card between Markdown files within its collection
should not change its identity.

Editing a question or answer should not change its identity.

Changing a card's category should not automatically change
its permanent identifier.

The identifier prefix represents its original registration
namespace and should not be treated as the authoritative
current category after reassignment.

Moving cards between collections will require an explicit
migration procedure to preserve or map their identities.

## Categories and Subcategories

Categories are maintained in a separate YAML configuration.

A category definition may include:

    categories:
      ELE:
        name: Electronics
        color: "#548235"
      SCI:
        name: Science
        color: "#4472C4"

Categories support:

- Card registration namespaces.
- Physical card organization.
- Category indicators.
- Printing selection.
- Collection browsing.
- Category-based reporting.

Subcategories provide an additional level of organization
within a category.

Categories and subcategories should remain user-configurable.

The application must not assume that particular subjects or
educational disciplines exist within every collection.

Category definitions should be validated before card
registration or PDF generation.

## Tags and Overlapping Subjects

Tags provide flexible classification across overlapping
educational subjects.

For example, a card describing retrieval-augmented generation
may be relevant to:

- Artificial intelligence.
- Software development.
- Solution architecture.
- Sales Engineering.
- Enterprise security.

The card should have one canonical source location rather
than multiple independently maintained copies.

Folders provide physical organization.

Categories provide primary classification and printing groups.

Subcategories provide focused topic organization.

Tags provide additional relationships and discovery.

Tags should remain optional.

## Duplicate and Similarity Detection

CardPress should identify potentially duplicated content
without requiring external AI services.

Initial detection mechanisms may include:

- Duplicate card identifiers.
- Exact question matching.
- Normalized question matching.
- Alternative question matching.
- Fuzzy text comparison.
- Similar answer comparison.

Normalization may include case conversion, whitespace
normalization, and appropriate punctuation handling.

The application should preserve meaningful distinctions,
including negation, numerical values, and technical terminology.

Similarity warnings should identify the relevant existing
card and its source file.

Potential duplicates should be presented for user review.

Similar questions may intentionally have different answers.

Different questions may intentionally share similar answers.

No content should be automatically merged or deleted.

## Optional Semantic Analysis

Future integrations may provide semantic similarity
detection using local embedding models.

Potential approaches include:

- Local sentence embedding models.
- Cached numerical representations of card content.
- Cosine similarity.
- Incremental embedding updates.
- Optional external embedding services.

Semantic analysis should remain independent of the basic
collection management workflow.

Core functionality must remain available without AI models,
external accounts, or API keys.

External processing of private content requires explicit
user authorization.

## Revision and Change Tracking

CardPress should distinguish between card identity and
card content revisions.

Changes to questions, answers, alternative wording, and
other relevant content may require a new revision.

A normalized content hash can help identify meaningful
changes without relying exclusively on file modification
timestamps.

The application should distinguish between:

- Unregistered cards.
- Registered but unprinted cards.
- Previously printed cards.
- Modified cards requiring replacement.
- Archived cards.

Changing Markdown file formatting alone should not
necessarily create a new revision.

Changes affecting printed presentation, such as category
names or indicators, may also make a physical card outdated.

Content revisions and rendering settings should be tracked
separately where practical.

## Printing History

Generating a PDF does not prove that a physical document
was successfully printed.

The application should maintain separate records for:

- PDF generation.
- Print batch creation.
- User-confirmed printing.
- Reprints.
- Superseded card revisions.

A generated print batch may record:

- Batch identifier.
- Creation timestamp.
- Selected card identifiers.
- Selected card revisions.
- Content hashes.
- Output filename.
- Paper size and layout.
- Printer profile.
- Printing confirmation status.

Users should be able to confirm a print batch after
successfully producing the physical cards.

Confirmation should reference the exact card revisions
included in the generated batch.

Modifying a card after PDF generation must not cause the
new revision to be incorrectly marked as printed.

## PDF Rendering

PDF generation should use exact physical dimensions rather
than approximate screen-based layouts.

The primary card size is:

- Width: 5 inches.
- Height: 3 inches.
- Width: 127 mm.
- Height: 76.2 mm.
- PDF dimensions: 360 x 216 points.

ReportLab provides precise positioning and page dimensions.

Rendering should remain independent of content registration,
collection management, and menu navigation.

The renderer should receive validated card content and
explicit rendering options.

## Paper Sizes and Layouts

Initial paper formats:

| Paper | Dimensions |
|---|---|
| US Letter | 8.5 x 11 inches |
| A4 | 210 x 297 mm |

Both paper formats can geometrically accommodate four or
five standard 3x5-inch cards using appropriate layouts.

The five-card layout combines landscape and rotated
card positions.

It occupies eight inches of page width.

Approximate horizontal margins when centered:

| Paper | Side margin |
|---|---|
| US Letter | 6.35 mm |
| A4 | 3.4 mm |

Printer capabilities may limit practical use of the
five-card layout.

A four-card layout should provide a fallback for printers
requiring larger horizontal margins.

Additional paper sizes and card dimensions may be
introduced in future releases.

## Duplex Printing

The initial duplex format assumes portrait-oriented paper
with long-edge flipping.

The front and back page layouts must account for:

- Mirrored horizontal card positions.
- Rotated card placement.
- Correct reading orientation.
- Partially filled sheets.
- Printer alignment corrections.

The back of each card must correspond to its front after
the printed sheet is cut.

The back page should be generated using the appropriate
position transformation rather than simply reversing the
order of the cards.

Alternative duplex modes may be supported later.

## Crop Marks and Cutting Guides

CardPress should support:

- Crop marks.
- Full cutting lines.
- No cutting guides.

Cutting guides should support conventional straight-edge
paper cutters.

Front-side guides should normally define the cutting
positions to avoid conflicting marks caused by imperfect
duplex registration.

Calibration should help determine whether crop marks are
inside the printer's printable area.

## Typography and Content Overflow

Card layouts should prioritize readability over maximum
content density.

The initial layout should provide:

- A visible card identifier.
- Category information.
- A prominent primary question.
- Optional alternative wording.
- Concise answer content.
- Optional revision information.
- Configurable category indicators.

Automatic font size adjustment should be limited.

Content that cannot fit within readable limits should
produce a clear validation warning or rendering error.

The application must not silently truncate card content.

Embedded Unicode fonts and expanded international language
support should be considered during future development.

## Printer Calibration

Printer calibration is a core CardPress capability.

Calibration should help users determine:

- Printable margins on all four edges.
- Horizontal and vertical scaling accuracy.
- Front and back alignment.
- Duplex orientation.
- Crop mark visibility.
- Compatibility with available card layouts.

Standalone calibration PDFs are maintained in the public
repository:

- examples/printer-calibration-letter.pdf
- examples/printer-calibration-a4.pdf

Users should be able to download these files without
installing CardPress.

The application should also provide calibration document
generation.

## Printer Profiles

Printer profiles should remain separate from individual
educational collections.

A single printer may be used with multiple collections.

A printer profile may include:

- Profile name.
- Printer manufacturer and model.
- Operating system.
- Paper size.
- Media type.
- Left printable margin.
- Right printable margin.
- Top printable margin.
- Bottom printable margin.
- Horizontal duplex correction.
- Vertical duplex correction.
- Preferred card layout.
- Preferred cutting guide style.

Separate profiles may be appropriate for different paper
types, printer drivers, or operating systems.

Measured margins should be used to identify viable layouts
and warn about potentially clipped content or cutting guides.

## Cross-Platform Printing Strategy

The initial application generates PDF documents rather
than directly controlling printer hardware.

Users print the resulting PDFs using their preferred
operating system's PDF viewer.

Optional platform-specific functionality may open the
generated PDF automatically.

The application should remain functional on headless
systems where graphical PDF viewers are unavailable.

Direct printer integration may be introduced later if
sufficient demand exists.

## Persistent Storage and Safe Updates

Markdown and YAML files remain the primary content and
configuration formats.

JSON may be used for application-managed registries,
print history, and other internal state.

Persistent data should include schema version information
where appropriate.

Safe update procedures should include:

- Validation before modification.
- Temporary files for pending writes.
- Atomic replacement where supported.
- Backups of affected user files.
- Cross-platform file locking.
- Clear error reporting.
- Recovery from interrupted operations.

Operations updating multiple files should account for
partial completion.

Atomic replacement of one file does not guarantee that
updates involving several files are collectively atomic.

Registration and recovery procedures should preserve
consistency between Markdown files and registry state.

## Application Configuration

Global application preferences should remain separate from
portable collection data.

Global preferences may include:

- Recently opened collections.
- Active collection.
- Default printer profile.
- User interface preferences.
- Optional integration settings.

Operating system-specific application configuration
directories should be used where appropriate.

Collection-specific settings should remain within their
respective collection directories.

No absolute user-specific filesystem paths should be
required by the public repository.

## Privacy Architecture

CardPress is designed for local-first operation.

The public application repository must remain separate from
private user collections.

Private information may include:

- Card questions and answers.
- Category configurations.
- Printing history.
- Practice history.
- Registration state.
- Generated PDFs.
- Backups.
- Optional integration credentials.

Gitignore rules provide an additional safeguard but should
not be treated as a security boundary.

Normal application operation should not require network
access after installation of required dependencies.

Optional external integrations must clearly disclose when
content will leave the local system.

## Content Interoperability

CardPress should provide a common internal card
representation independent of source format.

External content may originate from:

- Markdown files.
- CSV and TSV files.
- JSON files.
- Spreadsheets.
- Anki exports.
- Supported flashcard platform exports.
- Openly licensed educational datasets.
- Documented external APIs.

Importers should normalize external content into the
CardPress content model.

Exporters should convert validated CardPress content into
supported external formats.

Import and export operations should preserve identifiers,
categories, tags, and attribution where practical.

The application should report unsupported or lost fields
rather than silently discard significant content.

## Public Educational Content Repository

Larger public educational collections are intended to be
maintained in a companion repository:

    cardpress-decks

The primary CardPress application repository will retain
a small collection of general educational examples.

The companion repository may contain:

    cardpress-decks/
      README.md
      LICENSE
      decks/
        electronics/
        science/
        sales-engineering/
        artificial-intelligence/
        networking/
      learning-paths/
      scripts/
      sources/
      docs/

Subject directories should be created as content becomes
available.

Educational content should not depend on the internal
implementation of the CardPress application.

Each independently maintained collection should have its
own appropriate configuration and attribution information.

## Conversion Utility Architecture

Generic import and export functionality should initially
reside within CardPress.

Examples include:

- CSV import.
- TSV import.
- JSON import and export.
- Anki import and export.
- General-purpose field mapping.

Collection-specific content preparation scripts should
reside within the companion content repository.

Examples include:

- Preparing a particular public dataset.
- Applying subject-specific tags.
- Normalizing educational source material.
- Regenerating a published collection.

A separate cardpress-importers repository may be considered
if the integration ecosystem becomes sufficiently large.

## Curated Learning Paths

Future learning paths may reference cards from multiple
collections.

A learning path may select cards using:

- Collection identifiers.
- Explicit card identifiers.
- Categories.
- Subcategories.
- Tags.
- Difficulty levels.
- Other supported metadata.

Learning paths should reference canonical card content
rather than maintain duplicate questions and answers.

Explicit card selections may provide a reproducible
learning path.

Dynamic tag-based selections may evolve as collections
receive new content.

Both approaches may be useful for different purposes.

## Future Digital Applications

The content architecture should support future web and
mobile learning applications.

Potential digital capabilities include:

- Interactive flashcard review.
- Randomized practice.
- Spaced repetition.
- Offline operation.
- Practice groups.
- Learning progress tracking.
- Curated learning paths.
- Timed responses.
- Audio-recorded responses.

A Progressive Web App may provide an initial approach
to cross-platform digital learning.

Native mobile applications may be considered later.

No specific web framework or mobile development technology
has been selected.

Digital learning applications should maintain practice
history independently of educational source content.

Card identity and revision information should allow
applications to associate learning history with cards
as their content evolves.

## Shared Content Specification

The Markdown content format and associated metadata
represent the interoperability contract between CardPress,
public content collections, and future applications.

The specification should eventually define:

- Format versioning.
- Required and optional card fields.
- Card identity rules.
- Collection identity rules.
- Category definitions.
- Tag conventions.
- Revision semantics.
- Attribution and licensing metadata.
- Collection manifests.
- JSON interchange representation.
- Learning path references.

Markdown should remain the human-editable source of truth.

JSON may provide a convenient machine-readable exchange
format for applications implemented in other languages.

Format changes should be documented and should include
migration guidance when necessary.

## Testing Architecture

Automated tests should remain independent of actual
printer hardware.

Test coverage should include:

- Markdown parsing.
- Category validation.
- Collection discovery.
- Identifier allocation.
- Registry persistence.
- Duplicate detection.
- Revision tracking.
- Safe file updates.
- Error recovery.
- Menu navigation.
- PDF page dimensions.
- Card geometry.
- Duplex transformations.
- Partial sheet handling.
- Printer profile validation.

Temporary directories and neutral educational fixtures
should be used for testing.

Cross-platform continuous integration should verify
supported Python versions on Windows, Linux, and macOS.

Physical printer testing remains a separate acceptance
requirement.

## Architectural Constraints

The following constraints guide development:

- No mandatory database server.
- No mandatory cloud service.
- No mandatory AI integration.
- No mandatory user account.
- No mandatory network connection during normal use.
- No administrator or root privileges required.
- No unnecessary duplication of educational content.
- No automatic deletion or merging of user cards.
- No silent replacement of existing user content.
- No dependency on a particular graphical interface.

These constraints may be revisited if future requirements
justify a change.

## Decisions Deferred

The following decisions remain open:

- Web application framework.
- Native mobile development framework.
- Final digital practice data model.
- Cloud synchronization architecture.
- Public educational content licensing policy.
- Advanced Markdown rendering capabilities.
- International font selection.
- Image and mathematical notation support.
- Direct printer integration.
- Standalone application packaging.
- Separate integration repository.

These decisions should be made when their associated
functionality becomes a development priority.

## Related Documentation

- [Project overview](../README.md)
- [Development roadmap](../ROADMAP.md)
- [Changelog](../CHANGELOG.md)
- [Contribution guidelines](../CONTRIBUTING.md)
- [Markdown content format](MARKDOWN_FORMAT.md)
- [Prototype usage guide](PROTOTYPE_USAGE.md)
- [Printing guide](PRINTING.md)
- [Printer calibration guide](PRINTER_CALIBRATION.md)
- [Testing guide](TESTING.md)

This document should evolve alongside the application.

Significant architectural changes should be documented here
or in dedicated architecture decision records as the project
grows.
