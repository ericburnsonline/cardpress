# CardPress Development Roadmap

## Vision

CardPress aims to provide an open, cross-platform, local-first
ecosystem for creating, organizing, maintaining, and publishing
flashcards for physical and digital learning.

The project emphasizes:

- Reliable physical flashcard production.
- Human-readable, portable content.
- Separation of educational content from application logic.
- User ownership of content and learning data.
- Compatibility with existing flashcard platforms.
- Minimal dependencies and straightforward installation.
- Extensibility without unnecessary complexity.
- No mandatory subscriptions, accounts, or external AI services.

Physical flashcard production is the initial focus. Future
applications may extend the same content into browser-based
and mobile learning experiences.

## Development Principles

- Markdown remains the primary human-editable content format.
- Categories and application settings remain externally configurable.
- Card identifiers are permanent once assigned.
- Educational content is independent of its presentation.
- Core application logic is independent of the user interface.
- Private collections remain local by default.
- User files are protected through validation, backups, and
  safe file update procedures.
- New functionality should include appropriate documentation
  and automated tests.
- Planned features should not be represented as implemented
  until they have been verified.

## v0.1 - Physical Printing Prototype

Establish the foundation for reliable physical flashcard
production.

### Implemented in the prototype

- [x] Markdown-based question and answer format.
- [x] Unique card identifiers.
- [x] Categories and subcategories.
- [x] Alternative question wording.
- [x] Bullet-based answers.
- [x] External YAML category configuration.
- [x] Exact 3x5-inch card dimensions.
- [x] Four-card and five-card US Letter layouts.
- [x] Double-sided PDF generation.
- [x] Front and back card alignment.
- [x] Configurable category color indicators.
- [x] Category-based printing.
- [x] Individual card selection.
- [x] Crop marks and optional cutting lines.
- [x] Duplex alignment adjustments.
- [x] Printer calibration PDFs.
- [x] General educational sample deck.
- [x] Printable US Letter and A4 sample PDFs.
- [x] Initial automated regression tests.

### Remaining validation and enhancements

- [ ] Complete physical printer testing.
- [ ] Verify cardstock feeding and duplex alignment.
- [ ] Evaluate typography and card readability.
- [ ] Validate crop marks with physical paper cutters.
- [ ] Integrate native A4 selection into the Python generator.
- [ ] Verify operation across supported operating systems.

## v0.2 - Menu-Driven Application

Transform the printing prototype into a practical,
interactive flashcard management application.

### User interface

- [ ] Numbered terminal-based menus.
- [ ] Consistent menu navigation and confirmation prompts.
- [ ] First-run configuration wizard.
- [ ] Collection selection and creation.
- [ ] Remember the previously selected collection.
- [ ] Collection summary and statistics.
- [ ] Interactive category management.
- [ ] Card browsing and searching.
- [ ] Clear validation and error reporting.
- [ ] Context-sensitive help.

### Collection management

- [ ] Support multiple independent collections.
- [ ] Recursively scan directories containing Markdown files.
- [ ] Support multiple categories within a single Markdown file.
- [ ] Support authoring cards without identifiers.
- [ ] Automatically assign permanent card identifiers.
- [ ] Maintain a persistent numbering registry.
- [ ] Prevent reuse of previously assigned identifiers.
- [ ] Preview registration changes before modifying source files.
- [ ] Back up Markdown files before automated changes.
- [ ] Detect duplicate identifiers and identical questions.
- [ ] Detect similarly worded questions.
- [ ] Compare questions against existing alternative wording.
- [ ] Support optional card tags.
- [ ] Validate category configuration.

### Printing

- [ ] Generate cards from the interactive menu.
- [ ] Print an entire collection.
- [ ] Select cards by category or subcategory.
- [ ] Select cards by Markdown source file.
- [ ] Select individual cards.
- [ ] Generate separate PDFs for different categories.
- [ ] Support colored cardstock and monochrome printing.
- [ ] Display estimated paper usage before generation.
- [ ] Provide printer calibration menus.
- [ ] Save basic printer profiles.

### Cross-platform support

- [ ] Package CardPress as a Python application.
- [ ] Provide Windows launch scripts.
- [ ] Provide Linux launch scripts.
- [ ] Provide macOS launch scripts.
- [ ] Use cross-platform filesystem and locking mechanisms.
- [ ] Use appropriate application configuration directories.
- [ ] Support headless operation where practical.
- [ ] Establish automated cross-platform testing.

## v0.3 - Incremental Printing and Collection Maintenance

Reduce the effort required to maintain growing physical
flashcard collections.

- [ ] Detect newly added cards.
- [ ] Detect modified questions and answers.
- [ ] Track card content hashes.
- [ ] Automatically manage card revisions.
- [ ] Track generated print batches.
- [ ] Distinguish PDF generation from confirmed printing.
- [ ] Generate only newly added cards.
- [ ] Generate only modified cards.
- [ ] Generate all cards pending printing.
- [ ] Filter pending cards by Markdown source file.
- [ ] Maintain printing history.
- [ ] Support archived and retired cards.
- [ ] Report collection statistics.
- [ ] Filter cards by tags.
- [ ] Improve backup and recovery procedures.

### Advanced printer management

- [ ] Support multiple saved printer profiles.
- [ ] Store printable margins for each paper edge.
- [ ] Store horizontal and vertical duplex corrections.
- [ ] Associate printer profiles with paper sizes and media.
- [ ] Warn when a layout exceeds printable margins.
- [ ] Recommend compatible card layouts.
- [ ] Improve metric measurement support.
- [ ] Explore additional card dimensions.

## v0.4 - Content Interoperability

Allow users to reuse existing educational content without
manually recreating flashcards.

### Import capabilities

- [ ] Generic CSV importer.
- [ ] Generic TSV importer.
- [ ] Generic JSON importer.
- [ ] Configurable question and answer field mapping.
- [ ] Spreadsheet-based content import.
- [ ] Anki text export import.
- [ ] Anki packaged deck import.
- [ ] Quizlet-supported text export import.
- [ ] Openly licensed educational dataset imports.
- [ ] Open Trivia Database integration.
- [ ] Duplicate detection during imports.
- [ ] Category and tag mapping.

### Export capabilities

- [ ] Standardized JSON representation.
- [ ] CSV and TSV export.
- [ ] Anki-compatible export.
- [ ] Portable collection packages.
- [ ] Machine-readable collection manifests.

### Content attribution

- [ ] Optional original author information.
- [ ] Optional source URLs.
- [ ] Content license metadata.
- [ ] External card identifiers.
- [ ] Import timestamps.
- [ ] Collection-level attribution.
- [ ] Preserve attribution when converting content.

External integrations should use supported export formats,
documented APIs, or appropriately licensed datasets.

## v0.5 - Advanced Collection Analysis

Improve collection quality and reduce unnecessary
duplication as collections grow.

### Local analysis

- [ ] Normalized question matching.
- [ ] Configurable fuzzy matching thresholds.
- [ ] Similar answer detection.
- [ ] Combined question and answer comparison.
- [ ] Collection-wide similarity reports.
- [ ] Review and resolve potential duplicates.
- [ ] Identify excessively long card content.
- [ ] Detect incomplete or inconsistent metadata.

Similarity warnings should assist users in making decisions.
Cards should never be automatically merged or deleted without
user approval.

### Optional AI integrations

- [ ] Explore locally hosted sentence embedding models.
- [ ] Cache embeddings for incremental similarity analysis.
- [ ] Explore semantic duplicate detection.
- [ ] Explore optional Ollama integration.
- [ ] Explore optional external AI APIs.
- [ ] Explore AI-assisted categorization.
- [ ] Explore AI-assisted alternative question generation.
- [ ] Explore AI-assisted card consolidation.

AI integrations must remain optional. Core application
functionality must not depend on AI services or API keys.

Private content must not be transmitted to external services
without the user's explicit authorization.

## Content Architecture

CardPress separates educational content from the applications
that consume it.

The same underlying card content should be usable for:

- Physical flashcard publishing.
- Desktop applications.
- Browser-based learning.
- Mobile learning.
- Third-party flashcard applications.
- Custom educational tools.

### Shared content specification

The CardPress content specification will evolve to define:

- Markdown card structure.
- Permanent card identifiers.
- Collection identifiers.
- Categories and subcategories.
- Alternative question wording.
- Questions and answers.
- Optional tags.
- Revision information.
- Content attribution and licensing.
- Collection manifests.
- Format versioning.
- A standardized JSON representation.

Card identifiers should be unique within their collection.
Applications referencing cards across collections should use
both the collection identifier and the card identifier.

Existing identifiers should remain stable when cards are
edited or moved between source files.

## Public Educational Collections

Larger educational collections are intended to be maintained
independently of the primary CardPress application.

The proposed companion repository is:

    cardpress-decks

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

The primary CardPress repository will retain a small set of
demonstration cards and printable examples for documentation
and regression testing.

### Collection organization

Public collections may be organized into broad subject
directories, for example:

    cardpress-decks/
      decks/
        sales-engineering/
        artificial-intelligence/
        electronics/
        science/
        networking/
      learning-paths/
      scripts/
      sources/
      docs/

Subject directories should be created as content becomes
available rather than establishing an exhaustive hierarchy
in advance.

Directory structure is an organizational convenience, not
a rigid classification system.

### Categories, subcategories, and tags

Each organizational mechanism serves a different purpose:

- Folders provide canonical content locations.
- Categories support grouping, numbering, and printing.
- Subcategories provide more focused topic organization.
- Tags support discovery across overlapping subject areas.
- Learning paths provide curated selections of existing cards.

A card may be relevant to multiple subjects without requiring
multiple copies of the same content.

For example, a card covering retrieval-augmented generation
may be relevant to artificial intelligence, Sales Engineering,
solution architecture, and enterprise security.

The card should have one canonical source location and may
include multiple tags representing those relationships.

### Curated learning paths

Future learning paths may reference existing cards across
multiple subject areas.

Potential examples include:

- Sales Engineering Essentials.
- Enterprise AI for Sales Engineers.
- Solution Architecture Fundamentals.
- Cybersecurity Fundamentals.
- Raspberry Pi Workshop.
- Observability for Beginners.
- Linux System Administration.

Learning paths should reference existing content rather than
duplicate it.

- [ ] Define a learning path specification.
- [ ] Support cross-collection card references.
- [ ] Support tag-based card selection.
- [ ] Support explicitly selected cards.
- [ ] Validate learning path references.
- [ ] Generate printable decks from learning paths.
- [ ] Export learning paths for digital applications.

## Conversion Utility Architecture

Generic content conversion utilities should initially be
maintained within the CardPress application.

Examples include:

- CSV conversion.
- TSV conversion.
- JSON conversion.
- Anki import and export.
- General category and field mapping.

Collection-specific preparation scripts should reside with
the collections they maintain.

Examples include:

- Preparing an openly licensed educational dataset.
- Normalizing a particular source collection.
- Adding subject-specific categories and tags.
- Regenerating a collection from documented source material.
- Preserving source attribution and licensing.

A separate cardpress-importers repository may be considered
if the number or complexity of integrations warrants it.

## Future Digital Learning Applications

CardPress may eventually extend beyond physical flashcard
production into interactive digital learning.

Potential capabilities include:

- Browser-based flashcard practice.
- Mobile-friendly interfaces.
- Offline learning.
- Randomized card selection.
- Category and tag filtering.
- Spaced repetition.
- Practice history.
- Learning progress tracking.
- User-defined practice groups.
- Personalized learning paths.
- Timed responses.
- Audio-recorded responses.
- Import and export of learning data.
- Integration with physical flashcard collections.

A Progressive Web App may provide a practical initial approach
to supporting desktop and mobile learning through a shared
codebase.

Native mobile applications may be considered if their benefits
justify the additional development and maintenance effort.

No specific web framework or mobile development platform has
been selected.

## Proposed Repository Ecosystem

| Repository | Purpose | Status |
|---|---|---|
| cardpress | Physical publishing and collection management | Active |
| cardpress-decks | Public educational content | Proposed |
| cardpress-importers | Standalone conversion utilities | Optional |
| cardpress-web | Browser-based learning | Future |
| cardpress-mobile | Mobile learning applications | Future |

Additional repositories should be created only when active
development or content maintenance justifies them.

Applications should share a documented content specification
rather than depend on one another's internal implementations.

## Additional Future Enhancements

### Printing and presentation

- [ ] Additional international paper sizes.
- [ ] Metric flashcard dimensions.
- [ ] Custom card dimensions.
- [ ] Direct printing onto index cards.
- [ ] Additional page layout algorithms.
- [ ] Custom card templates.
- [ ] Embedded Unicode fonts.
- [ ] Improved international language support.
- [ ] Mathematical notation.
- [ ] Images and diagrams.
- [ ] QR codes and external resource references.
- [ ] Optional direct printer integration.

### Distribution

- [ ] Python package distribution.
- [ ] Simplified dependency installation.
- [ ] Standalone application packages.
- [ ] Windows distribution.
- [ ] Linux distribution.
- [ ] macOS distribution.
- [ ] Raspberry Pi compatibility testing.
- [ ] Release archives and downloadable examples.

### Documentation and quality

- [ ] Comprehensive user guide.
- [ ] Developer documentation.
- [ ] Content authoring guide.
- [ ] Import and export documentation.
- [ ] Printer troubleshooting guide.
- [ ] Physical acceptance testing procedures.
- [ ] Expanded automated regression testing.
- [ ] Cross-platform continuous integration.
- [ ] Accessibility and usability improvements.

## Privacy and Licensing

CardPress will maintain a clear distinction between application
source code, public educational content, and private user data.

- Application source code is distributed under the MIT License.
- Public educational collections may use separate content licenses.
- Imported content must retain applicable attribution and license
  requirements.
- Private collections should be stored outside public repositories.
- Generated personal documents should not be committed to Git.
- External services must remain optional.
- Users should retain access to their content in portable formats.

Content licensing decisions will be documented independently
within public collection repositories.

## Release Strategy

| Milestone | Primary objective |
|---|---|
| v0.1 | Physical printing prototype |
| v0.2 | Menu-driven application and collection management |
| v0.3 | Incremental printing and collection maintenance |
| v0.4 | Content import and export |
| v0.5 | Advanced collection analysis and optional AI |
| Future | Digital learning applications |
| v1.0 | Stable, documented, cross-platform application |

Release numbers and feature groupings are planning targets
rather than fixed commitments.

The priority is to deliver useful, tested functionality in
manageable increments without introducing unnecessary
architectural complexity.

## Roadmap Maintenance

This roadmap is a living document.

Features may be reprioritized based on:

- User feedback.
- Physical printing results.
- Technical feasibility.
- Maintenance requirements.
- Community contributions.
- Educational opportunities.
- Compatibility with the shared content specification.

Completed functionality should be recorded in CHANGELOG.md.

Detailed implementation tasks and defects should be tracked
through GitHub Issues.

Architectural decisions should be documented separately from
the development roadmap.
