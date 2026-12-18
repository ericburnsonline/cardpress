# Contributing to CardPress

Thank you for your interest in contributing to CardPress.

CardPress aims to provide an open, cross-platform, local-first
system for creating, organizing, and publishing flashcards
for physical and digital learning.

Contributions are welcome from developers, educators,
technical professionals, and anyone interested in improving
the creation and use of flashcards.

## Ways to Contribute

Contributions do not need to involve programming.

Examples include:

- Reporting bugs.
- Suggesting features.
- Improving documentation.
- Testing printer compatibility.
- Testing physical card layouts.
- Testing on different operating systems.
- Improving accessibility and usability.
- Developing content import and export integrations.
- Improving automated tests.
- Contributing educational sample content.
- Reviewing the content format specification.

Larger educational collections may eventually be maintained
in a separate cardpress-decks repository.

## Before Contributing

Review the following resources:

- [README.md](README.md) - Project overview.
- [ROADMAP.md](ROADMAP.md) - Development priorities.
- [CHANGELOG.md](CHANGELOG.md) - Completed changes.

Review existing GitHub Issues before opening a new issue
or beginning substantial development work.

For significant architectural changes or new functionality,
consider opening an issue to discuss the proposed approach
before submitting a pull request.

## Development Principles

Contributions should support the following principles:

- Keep the application accessible and straightforward.
- Preserve human-readable, portable content.
- Maintain local-first functionality.
- Separate application logic from user interfaces.
- Separate educational content from application code.
- Avoid unnecessary external dependencies.
- Protect existing card identifiers and user data.
- Preserve backward compatibility where practical.
- Support cross-platform operation.
- Document significant architectural decisions.
- Avoid unnecessary complexity.

Core functionality must not require an online account,
subscription, AI service, or external API key.

## Development Environment

The project targets Python 3.11 and later.

Target operating systems include:

- Windows.
- Linux.
- macOS.

Raspberry Pi and other Linux-based systems may also be
supported where practical.

Use a Python virtual environment for development.

Install dependencies using the project's requirements file
once it is available.

New dependencies should have a clear purpose and should
be documented before being introduced.

## Coding Conventions

Follow established Python development conventions,
including PEP 8 where practical.

### Naming

- Repository names: lowercase, hyphen-separated when needed.
- Python packages and modules: lowercase.
- Functions and variables: snake_case.
- Classes: PascalCase.
- Constants: UPPER_SNAKE_CASE.
- Product name: CardPress.
- Version tags: vMAJOR.MINOR.PATCH.

### Code Organization

- Organize modules by responsibility.
- Keep business logic independent of menu navigation.
- Avoid duplicating functionality across modules.
- Use descriptive function and variable names.
- Prefer small, testable functions.
- Use type hints where they improve clarity.
- Document non-obvious implementation decisions.
- Provide actionable error messages.

### Terminal Interface

The planned primary interface uses numbered terminal menus.

Interface conventions should include:

- Consistent headings and menu formatting.
- Predictable navigation.
- Zero (0) for Back or Exit.
- Clear confirmation prompts.
- Graceful handling of invalid input.
- Graceful handling of canceled operations.
- Readable output without requiring terminal colors.
- No unnecessary clearing of previous terminal output.

Application functionality should remain independent of
the terminal interface so that future interfaces can reuse it.

## Cross-Platform Compatibility

Avoid operating system-specific assumptions in shared
application logic.

In particular:

- Use pathlib for filesystem paths.
- Use explicit UTF-8 text encoding.
- Handle Windows and Unix line endings.
- Support paths containing spaces.
- Consider Unicode filenames.
- Use cross-platform file locking where necessary.
- Avoid requiring administrator or root privileges.
- Avoid hardcoded user directory locations.
- Isolate platform-specific functionality.

Platform-specific functionality, such as opening a PDF
viewer, should be isolated behind a common interface.

Do not claim support for an operating system until the
relevant functionality has been tested.

## Protecting User Data

Markdown files are intended to remain the primary
human-editable source of card content.

Changes to user content must be handled carefully.

Operations that modify existing user files should:

- Validate input before making changes.
- Explain the proposed changes.
- Request confirmation when appropriate.
- Create backups before significant modifications.
- Preserve existing card identifiers.
- Avoid silently overwriting user content.
- Use safe, atomic file replacement where practical.
- Report failures clearly.
- Support recovery from interrupted operations.

Previously assigned card identifiers should not be reused.

Potential duplicate cards should be reported for review,
not automatically deleted or merged.

Generating a printable PDF must not automatically indicate
that the physical cards have been successfully printed.

## Privacy

Never commit private user content to the public repository.

Examples of private content include:

- Personal flashcard collections.
- Confidential business information.
- Customer-specific information.
- User-specific category configurations.
- Local printer configurations.
- Card registration databases and registries.
- Printing and practice histories.
- Personal generated PDFs.
- API keys and credentials.
- Local backups.

Private collections should be maintained outside the
application repository.

The project's gitignore rules provide an additional
safeguard but are not a substitute for reviewing changes
before committing them.

Use neutral, fictional, or appropriately licensed content
when creating examples and automated test fixtures.

## Testing

New functionality should include appropriate automated
tests and documentation.

Python's built-in unittest framework is the preferred
starting point for automated regression testing.

Testing should cover normal operations, invalid input,
error handling, cancellation, and relevant edge cases.

### PDF and Layout Testing

Changes to PDF generation should verify:

- Correct paper dimensions.
- Exact physical card dimensions.
- Card placement without overlap.
- Front and back alignment.
- Correct card orientation.
- Crop mark placement.
- Text wrapping and readability.
- Content overflow handling.
- Category indicators.
- Correct handling of partially filled sheets.

US Letter and A4 layouts should be tested independently.

PDF documents must not be scaled in ways that alter
the intended physical card dimensions.

### Physical Printer Testing

Automated tests cannot fully verify physical printing.

Contributions involving printing or layout changes should
include physical testing where practical.

Useful printer test information includes:

- Printer manufacturer and model.
- Operating system.
- PDF viewer.
- Paper size.
- Paper or cardstock type.
- Printable margins.
- Duplex settings.
- Front and back alignment.
- Observed scaling differences.
- Cutting guide visibility.
- Any feeding or alignment problems.

Printer-specific findings should not automatically be
assumed to apply to all printers.

### Cross-Platform Testing

The project intends to use automated continuous integration
to test supported Python versions across Windows, Linux,
and macOS.

Passing automated tests does not replace physical printer
testing.

## Content Contributions

Educational examples should be accurate, concise,
and suitable for flashcard-based learning.

Content contributions should:

- Follow the documented Markdown card format.
- Use appropriate categories and subcategories.
- Preserve permanent identifiers when editing existing cards.
- Avoid unnecessary duplication.
- Include optional tags where useful.
- Use clear questions and concise answers.
- Include source attribution where appropriate.
- Respect applicable copyright and licensing requirements.

A card may be relevant to multiple subject areas.

Prefer tags and references to existing cards rather
than maintaining multiple copies of identical content.

## External Integrations

Import and export integrations should preserve the
portability and integrity of card content.

External integrations should use:

- Documented APIs.
- Supported export formats.
- User-provided files.
- Appropriately licensed datasets.

Do not introduce integrations that circumvent access
restrictions or violate applicable service terms.

Generic conversion utilities should remain independent
of specific educational collections.

Collection-specific preparation scripts may be maintained
alongside their corresponding content.

## Optional AI Integrations

AI functionality is optional and should not become
a dependency of the core application.

Potential AI integrations may support:

- Semantic similarity detection.
- Duplicate card analysis.
- Alternative question wording.
- Categorization.
- Educational content development.

Prefer local processing when practical.

Private content must not be transmitted to external
services without explicit user authorization.

AI-generated educational content and code should be
reviewed for accuracy, correctness, and licensing
considerations before being contributed.

## Documentation

Documentation is an important part of every contribution.

Update relevant documentation when introducing changes
to functionality, configuration, content formats,
installation, or user workflows.

Use:

- README.md for project overview and quick-start information.
- ROADMAP.md for planned development.
- CHANGELOG.md for completed changes.
- The docs directory for detailed documentation.
- GitHub Issues for implementation tasks and defects.

Do not describe planned functionality as already available.

Screenshots and generated examples must not expose
private user content.

## Git Workflow

Small documentation corrections may be committed directly
by project maintainers.

For substantial development changes:

1. Synchronize with the current main branch.
2. Create a descriptive development branch.
3. Implement the proposed changes.
4. Add or update relevant tests.
5. Run available automated tests.
6. Update documentation and the changelog.
7. Review all staged files.
8. Commit the changes.
9. Submit a pull request.
10. Address review feedback and test failures.

Keep pull requests focused on related changes.

Avoid combining unrelated functionality, formatting changes,
and bug fixes in a single pull request.

## Commit Messages

Use concise, descriptive commit titles.

Examples:

    Add printer calibration profile management
    Fix duplex alignment for rotated cards
    Add recursive Markdown collection scanning
    Improve duplicate question detection
    Document A4 printing requirements

Include an extended commit description when the change
requires additional explanation.

Descriptions may include:

- The purpose of the change.
- Significant implementation decisions.
- Testing performed.
- Compatibility considerations.
- Known limitations.

## Versioning and Releases

CardPress follows Semantic Versioning.

Release versions use the following format:

    vMAJOR.MINOR.PATCH

Record completed changes under Unreleased in CHANGELOG.md
until an official release is prepared.

Roadmap milestones are planning targets rather than
fixed release commitments.

## Licensing

CardPress application source code is distributed under
the MIT License.

By contributing application code, contributors agree
that their contributions may be distributed under
the project's software license.

Educational content may have separate licensing
requirements.

Imported content must retain applicable attribution
and licensing information.

Do not submit material that you do not have permission
to redistribute.

## Reporting Issues

When reporting a problem, include relevant information
such as:

- CardPress version.
- Operating system.
- Python version.
- Steps to reproduce the problem.
- Expected behavior.
- Actual behavior.
- Relevant error messages.
- Printer information, if applicable.

Use sanitized examples when reproducing problems.

Do not include confidential information, credentials,
or private flashcard collections in public GitHub Issues.

## Security and Privacy Concerns

Avoid publishing sensitive security or privacy details
in public issues.

Contact the repository maintainer privately when
reporting a potential vulnerability involving user data.

## Project Direction

CardPress prioritizes reliable physical flashcard production
and collection management.

Future development may include public educational
collections, additional content integrations, browser-based
practice, and mobile learning applications.

Contributions should support this direction while keeping
the initial application useful, maintainable, and
accessible.

Thank you for helping improve CardPress.
