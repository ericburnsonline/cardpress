# CardPress Markdown Content Format

## Purpose

CardPress uses Markdown as its primary human-editable
flashcard content format.

The format is intended to be:

- Easy to read and edit manually.
- Easy to generate programmatically.
- Compatible with version control.
- Suitable for AI-assisted content creation.
- Independent of a particular application or interface.
- Portable between physical and digital learning systems.
- Extensible without unnecessary complexity.

The same underlying content may eventually be used by:

- CardPress physical flashcard publishing.
- Public educational card collections.
- Desktop applications.
- Web applications.
- Mobile applications.
- Third-party flashcard platforms.
- Educational content conversion utilities.

## Specification Status

This document describes both the initial prototype format
and planned extensions to the CardPress content specification.

The initial prototype requires manually assigned card
identifiers.

Automatic identifier assignment, optional tags, collection
manifests, advanced metadata, and other extensions are
planned for subsequent releases.

Until those capabilities are implemented, users should
follow the registered card format when generating printable
cards with the initial prototype.

## Basic Card Structure

A Markdown file may contain one or more flashcards.

Each card consists of:

1. A card identifier or registration placeholder.
2. Card metadata.
3. A primary question.
4. Optional alternative question wording.
5. An answer.
6. A card separator.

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
- V: voltage in volts
- I: current in amperes
- R: resistance in ohms

---
```

The horizontal separator consists of three hyphens on
a separate line.

Use a separator between consecutive cards. A trailing
separator after the final card is recommended.

## Required and Optional Fields

| Field | Required | Status |
|---|---|---|
| Card identifier | Yes, after registration | Prototype |
| Category | Recommended; inferred from ID prefix if omitted | Prototype |
| Subcategory | No | Prototype |
| Revision | No; defaults to 1 | Prototype |
| Question | Yes | Prototype |
| Alternatives | No | Prototype |
| Answer | Yes | Prototype |
| Tags | No | Planned |
| Created | No | Planned |
| Modified | No | Planned |
| Author | No | Planned |
| Source | No | Planned |
| Source URL | No | Planned |
| License | No | Planned |
| External ID | No | Planned |
| Difficulty | No | Planned |
| Status | No | Planned |

Optional metadata should not be required for simple
flashcard collections.

The initial prototype rejects unsupported metadata fields.

Only Category, Subcategory, and Revision metadata should
be included when creating prototype-compatible cards.

Although Category can be inferred from the identifier
prefix, explicitly including it is recommended for
human readability and future interoperability.

## Card Identifiers

Registered cards use a permanent identifier consisting
of a prefix followed by a sequential number.

Examples:

```text
ELE-001
ELE-002
SCI-001
NET-042
```

Identifiers should remain unique within their collection.

Once assigned, an identifier should remain unchanged
when:

- A question is edited.
- An answer is updated.
- Alternative wording is added.
- A card is moved to another Markdown file.
- A card is assigned to a different category.
- A card is reprinted.

Previously assigned identifiers should not be reused.

The long-term design treats the identifier prefix as the
original registration namespace rather than the authoritative
current category.

The initial prototype still resolves categories using the
identifier prefix and requires any explicit Category field
to match the configured category name.

Changing a card's category without changing its permanent
identifier is a planned enhancement.

Users should not renumber existing cards merely to change
their classification.

## Creating Cards Without Identifiers

Automatic card registration is a planned capability.

Once implemented, users will be able to create cards
without knowing which identifiers have already been assigned.

Unregistered cards should use the following heading:

```markdown
# New Card

Category: Networking
Subcategory: Fundamentals

## Question

What is the purpose of DHCP?

## Answer

- Automatically assigns IP configuration.
- Provides IP addresses and subnet masks.
- May provide default gateway and DNS settings.
- Uses address leases.

---
```

Multiple cards may use the same New Card heading before
registration.

CardPress will scan the collection, determine the next
available identifier, and preview proposed changes.

Following user confirmation, CardPress will assign the
identifier and update the Markdown source file.

For example:

```markdown
# NET-042

Category: Networking
Subcategory: Fundamentals
Revision: 1
Created: 2026-12-18

## Question

What is the purpose of DHCP?

## Answer

- Automatically assigns IP configuration.
- Provides IP addresses and subnet masks.
- May provide default gateway and DNS settings.
- Uses address leases.

---
```

Users should not need to maintain sequential numbering
manually once automatic registration is available.

## Categories

Categories provide the primary classification of cards.

They support:

- Card registration namespaces.
- Category indicators.
- Physical card organization.
- Colored cardstock selection.
- Printing and filtering.
- Collection browsing.

Categories are defined in a separate YAML configuration
file rather than hardcoded into the application.

Example categories.yaml:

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

  VOC:
    name: Vocabulary
    color: '#C65911'
```

The Category field in a Markdown card should match a
configured category name.

Category prefixes should be unique within a collection.

Colors should use hexadecimal RGB notation.

Individual Markdown cards should not define their own
category colors.

## Subcategories

Subcategories provide a more focused classification
within a category.

Examples:

| Category | Subcategory |
|---|---|
| Science | Physics |
| Electronics | Analog Circuits |
| Networking | Routing |
| Artificial Intelligence | Retrieval-Augmented Generation |
| Sales Methodologies | MEDDIC |
| Vocabulary | English |

Subcategories are optional.

They do not require their own identifier namespace.

## Tags

Tags are a planned extension that will support flexible
classification across overlapping subject areas.

Example:

```markdown
# AIM-001

Category: Artificial Intelligence
Subcategory: Retrieval-Augmented Generation
Revision: 1
Tags: rag, generative-ai, enterprise-ai, sales-engineering

## Question

What is retrieval-augmented generation?

## Answer

- Retrieves relevant external information.
- Includes retrieved information in the model context.
- Helps ground generated responses.
- Can improve relevance and factual accuracy.

---
```

Recommended tag conventions:

- Use lowercase letters.
- Separate multiple tags with commas.
- Use hyphens within multiword tags.
- Avoid unnecessary abbreviations.
- Prefer established terminology.
- Reuse existing tags where appropriate.

Tags should not replace primary categories.

A card may belong to one primary category while having
multiple tags.

This allows a single card to participate in different
learning paths without duplicating its content.

## Questions

Each card must contain one primary question under the
Question heading.

Questions should:

- Be clear and concise.
- Focus on one concept or learning objective.
- Be understandable without surrounding cards.
- Avoid unnecessary background information.
- Avoid revealing the answer.
- Be suitable for independent recall.

Example:

```markdown
## Question

What is the difference between TCP and UDP?
```

Avoid combining several unrelated questions on one card.

## Alternative Questions

Alternative wording is optional.

Alternative questions should address substantially the
same concept as the primary question.

Example:

```markdown
## Question

What is the purpose of a subnet mask?

## Alternatives

- How does a device identify its local network?
- What distinguishes the network and host portions of an IPv4 address?
```

Alternatives can help users recognize a concept when
questions are phrased differently.

They may also assist future duplicate detection.

Alternative questions should not introduce unrelated
learning objectives.

## Answers

Answers appear under the Answer heading.

The recommended format is a concise bullet list.

Example:

```markdown
## Answer

- TCP is connection-oriented.
- TCP provides reliable, ordered delivery.
- UDP is connectionless.
- UDP does not guarantee delivery or ordering.
- Application requirements determine the appropriate choice.
```

Answers should emphasize recall rather than extensive
reading.

For short factual questions, a single bullet is sufficient.

Example:

```markdown
## Answer

- Ottawa
```

For more complex subjects, answers may contain:

- Definitions.
- Key characteristics.
- Decision criteria.
- Important distinctions.
- Advantages and disadvantages.
- Formulas.
- Short examples.
- Memory triggers.
- Practical applications.

Avoid unnecessarily long paragraphs.

## Physical Card Content Guidelines

The initial CardPress layout uses standard 3x5-inch
physical index cards.

Content length directly affects readability.

Recommended starting guidelines:

| Element | Suggested guideline |
|---|---|
| Primary question | One or two short sentences |
| Alternative questions | Zero to three |
| Answer bullets | One to eight |
| Complex answer bullets | Up to ten when concise |
| Answer style | Short phrases or concise sentences |
| Detailed explanations | Separate cards where practical |

These are authoring guidelines rather than fixed
character limits.

Actual content capacity depends on typography, line
wrapping, card layout, and rendering settings.

Content that cannot fit within readable limits should
be reported rather than silently truncated.

## Types of Flashcards

CardPress does not require all flashcards to follow
the same educational approach.

### Factual Recall

```markdown
## Question

What is the chemical symbol for copper?

## Answer

- Cu
```

### Conceptual Understanding

```markdown
## Question

Why are capacitors used for power supply decoupling?

## Answer

- Provide local stored energy.
- Support transient current demands.
- Reduce voltage fluctuations.
- Help reduce power supply noise.
```

### Comparison

```markdown
## Question

How does authentication differ from authorization?

## Answer

- Authentication verifies identity.
- Authorization determines permitted actions.
- Both are necessary for effective access control.
```

### Practical Application

```markdown
## Question

How can a Sales Engineer contribute to MEDDIC qualification?

## Answer

- Uncover underlying business and technical pain.
- Help establish measurable success criteria.
- Identify technical decision requirements.
- Develop and enable technical champions.
- Validate outcomes through demonstrations and POCs.
- Communicate technical risks to the sales team.
```

### Process Recall

```markdown
## Question

What are the basic steps for troubleshooting a system?

## Answer

- Establish symptoms and scope.
- Gather relevant evidence.
- Identify recent changes.
- Form and test hypotheses.
- Implement a corrective action.
- Verify the outcome.
- Document findings.
```

### Experience-Based Recall

Private or professional development collections may use
memory triggers rather than complete scripted responses.

Frameworks such as STAR may be useful where appropriate:

- Situation.
- Task.
- Action.
- Result.
- Follow-up considerations.

CardPress does not require or enforce a specific answer
framework.

## Markdown Formatting

The initial prototype supports a limited Markdown
structure rather than the complete Markdown specification.

For maximum compatibility, use:

- Standard headings.
- Plain text metadata.
- Plain text questions.
- Hyphen-prefixed answer bullets.
- Hyphen-prefixed alternative questions.
- Horizontal separators.
- Basic inline bold and italic formatting.

Examples of supported inline formatting:

    **Important terminology**
    *Emphasized text*

Advanced formatting may be supported in future releases:

- Nested lists.
- Tables.
- Code blocks.
- Mathematical notation.
- Images and diagrams.
- Hyperlinks.
- External resource references.
- Additional text formatting.

Do not assume that formatting supported by a general
Markdown viewer is supported by the CardPress PDF renderer.

When creating cards, prioritize readability and portability
over elaborate formatting.

## Revision Tracking

A registered card may include a revision number.

```markdown
Revision: 1
```

When meaningful card content changes, the revision number
may be incremented.

Examples of meaningful changes include:

- Correcting an answer.
- Adding important answer details.
- Changing the question.
- Adding alternative wording.
- Updating factual information.

Future CardPress releases will support automatic revision
tracking and detection of changed content.

Changing a card's revision must not change its permanent
identifier.

## Source Attribution and Licensing

Source metadata is a planned extension.

Cards derived from third-party educational content should
preserve applicable attribution and licensing information.

Example:

```markdown
Author: Original Content Author
Source: Example Educational Dataset
Source URL: https://example.org/dataset
License: CC-BY-4.0
External ID: question-12345
```

The values above are illustrative placeholders.

Do not invent authors, sources, URLs, or license information.

Collection-level attribution may be used when multiple
cards originate from the same source.

Imported content must comply with applicable licensing
requirements and redistribution permissions.

AI-assisted creation does not remove the need to verify
facts or respect third-party content rights.

## Collection Organization

Markdown files may contain multiple cards and categories.

A collection might be organized as follows:

```text
my-collection/
  collection.yaml
  categories.yaml
  decks/
    fundamentals.md
    advanced-topics.md
    practical-examples.md
  output/
```

Multi-file collection scanning is planned for future
CardPress releases.

Files may be organized by:

- Subject.
- Topic.
- Course.
- Book.
- Source material.
- Learning objective.

File organization should not determine card identity.

Moving a registered card between files within the same
collection should not change its identifier.

## Public Educational Collections

Larger educational collections may be maintained in
the companion cardpress-decks repository.

Example:

```text
cardpress-decks/
  decks/
    sales-engineering/
      collection.yaml
      categories.yaml
      meddic.md
      discovery.md
    artificial-intelligence/
      collection.yaml
      categories.yaml
      rag.md
      agentic-ai.md
    electronics/
      collection.yaml
      categories.yaml
      fundamentals.md
  learning-paths/
  scripts/
  sources/
```

Folders provide canonical content locations.

Categories and subcategories provide classification.

Tags provide relationships between overlapping subjects.

Future learning paths may reference cards from multiple
collections without duplicating their underlying content.

## Interoperability

Future CardPress importers and exporters should use
a common internal representation of card content.

Markdown remains the primary human-editable format.

JSON may provide a standardized machine-readable
representation for:

- Web applications.
- Mobile applications.
- External integrations.
- Content conversion utilities.
- Learning path definitions.
- Digital practice systems.

Card identifiers and collection identifiers should remain
stable across supported representations.

The final JSON specification will be documented separately.

## Creating Cards with ChatGPT or Other AI Assistants

AI assistants can help create new cards, convert educational
materials, identify alternative wording, and organize
content.

Users may provide this document and their category
configuration to an AI assistant before requesting cards.

The following reusable prompt is intended to produce
CardPress-compatible Markdown.

### Reusable CardPress Content Generation Prompt

Copy the prompt below into ChatGPT or another AI assistant.

Provide the desired subject, source material, category
configuration, and preferred number of cards.

```text
You are helping me create educational flashcards for
CardPress, a Markdown-based flashcard publishing system.

Generate flashcards suitable for printing on physical
3x5-inch index cards and for future digital learning.

CONTENT REQUIREMENTS

- Create accurate, concise, educational content.
- Focus each card on one concept or learning objective.
- Prefer active recall over passive reading.
- Include practical applications and comparisons where
  appropriate.
- Use concise answer bullets or memory triggers.
- Avoid unnecessarily long explanations.
- Do not invent facts, professional accomplishments,
  personal experiences, metrics, sources, or citations.
- If information is uncertain or missing, identify the
  limitation rather than inventing an answer.
- Preserve the terminology and meaning of any supplied
  source material.
- Do not reproduce proprietary educational material
  without appropriate permission.

CATEGORY REQUIREMENTS

- Use my supplied category configuration when available.
- Use category names exactly as configured.
- Suggest new categories separately when necessary.
- Do not silently introduce new categories.
- Use appropriate subcategories.
- If extended metadata is requested, include relevant
  lowercase, hyphen-separated tags.
- Avoid duplicating cards solely because they are
  relevant to multiple subjects.

QUESTION REQUIREMENTS

- Include one primary question per card.
- Include zero to three alternative questions when useful.
- Alternative questions should address the same concept.
- Avoid questions that reveal their answers.
- Avoid unnecessary repetition.

ANSWER REQUIREMENTS

- Use short, clear bullet points.
- Prefer approximately one to eight bullets.
- Use up to ten concise bullets for complex subjects
  when appropriate.
- Do not force simple factual answers into multiple bullets.
- Split excessively complicated topics into separate cards.
- Avoid complete scripted responses when memory triggers
  are more appropriate.
- Use STAR or another suitable framework only when it
  improves the learning objective.

CARD IDENTIFIERS

For future versions of CardPress with automatic card
registration, use the heading:

# New Card

Do not assign identifiers or guess the next available
card number.

If I request compatibility with the initial CardPress
prototype, use manually assigned identifiers.

For an existing collection, use only the identifier
prefixes and available numbers that I supply.

For a standalone example collection, you may assign
sequential identifiers starting at 001.

Never change an existing card's permanent identifier
unless I explicitly request an identity migration.

OUTPUT FORMAT

Produce valid CardPress Markdown using this structure:

# New Card

Category: [Configured category name]
Subcategory: [Appropriate subcategory]

## Question

[Primary question]

## Alternatives

- [Optional alternative question]
- [Optional alternative question]

## Answer

- [Answer or memory trigger]
- [Answer or memory trigger]

---

Omit the Alternatives section when it is not needed.

For prototype-compatible registered cards, replace
New Card with the assigned identifier and include:

Revision: 1

For initial prototype compatibility, include only
the following metadata fields:

- Category
- Subcategory
- Revision

Do not include Tags, Created, Modified, Author, Source,
Source URL, License, External ID, Difficulty, Status,
or other extended metadata unless the requested
CardPress version supports those fields.

When attribution is required but unsupported by the
requested version, provide it separately in an
accompanying collection README or attribution document.

Use only basic inline bold and italic formatting.
Avoid tables, nested lists, images, and code blocks
within individual cards.

Separate consecutive cards with three hyphens on
their own line.

Do not include Markdown code fences inside the deck.

DUPLICATE DETECTION

If I provide existing cards:

- Identify identical or substantially similar questions.
- Check against existing alternative question wording.
- Identify answers that substantially overlap.
- Suggest improvements or consolidation separately.
- Do not automatically delete or merge existing cards.

SOURCE ATTRIBUTION

If source material is supplied:

- Preserve applicable attribution and licensing.
- Do not invent missing attribution.
- Use original educational explanations where practical.
- Keep unsupported claims out of the cards.
- Distinguish source-derived information from additional
  general knowledge.

FINAL OUTPUT

Return the complete deck as one copyable Markdown block
or downloadable Markdown file.

Do not interleave commentary with the card content.

If necessary, provide category suggestions, duplicate
warnings, source limitations, and verification notes
separately from the deck.

Before completing the response, verify that every card
has a valid question, answer, category, and heading.

MY REQUEST

Subject:
[Specify subject]

Learning objectives:
[Specify learning objectives]

Target audience:
[Specify experience level]

Number of cards:
[Specify desired number]

CardPress compatibility:
[Initial prototype or future automatic registration]

Category configuration:
[Paste or attach categories.yaml]

Existing cards:
[Paste or attach existing content if available]

Source material:
[Paste or attach relevant material]

Additional instructions:
[Specify any other requirements]
```

### Example Request

After providing the reusable prompt, a user could request:

```text
Subject: MEDDIC and MEDDPICC

Learning objectives:
Understand sales qualification terminology and how
technical sales professionals apply the methodologies.

Target audience:
Sales Engineers and Solutions Consultants.

Number of cards:
20

CardPress compatibility:
Initial prototype

Category configuration:
MTH - Sales Methodologies
DSC - Discovery
VAL - Technical Validation

This is a new standalone collection. Assign sequential
identifiers beginning at 001 within each category.

Additional instructions:
Include both factual recall and practical application
questions. Use concise bullet answers.
```

### Reviewing AI-Generated Content

AI-generated cards should be reviewed before registration
or publication.

Review for:

- Factual accuracy.
- Appropriate categories.
- Duplicate questions.
- Answer clarity.
- Appropriate content length.
- Source attribution.
- Licensing requirements.
- Confidential or personal information.
- Compatibility with the requested CardPress version.

AI-generated content should not automatically be treated
as accurate or ready for publication.

## Privacy

Markdown collections may contain private information.

Personal collections should be maintained outside public
application repositories.

Review generated content before sharing it with external
AI services or publishing it online.

Public examples should use neutral, original, fictional,
or appropriately licensed educational content.

## Format Evolution

The CardPress content specification will evolve as
additional capabilities are implemented.

Changes should prioritize:

- Backward compatibility.
- Stable card identifiers.
- Human readability.
- Data portability.
- Clear migration procedures.
- Compatibility across physical and digital applications.

New metadata should remain optional whenever practical.

Significant format changes should be documented in the
changelog and associated specification documents.

## Related Documentation

- [Project overview](../README.md)
- [Development roadmap](../ROADMAP.md)
- [Architecture and design](DESIGN.md)
- [Sample Markdown deck](../examples/sample.md)
- [Example category configuration](../categories.example.yaml)
- [Contribution guidelines](../CONTRIBUTING.md)
