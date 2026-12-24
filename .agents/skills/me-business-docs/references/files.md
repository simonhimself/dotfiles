# Working file formats

`scripts/check.py` parses these files, so keep the marked parts exactly as
shown. Everything else in the files is free text.

## brief.md

```markdown
# Brief: <document title>

## Reader
<Who reads it, by name or role. What they already know. What is new to them.>

## Test
<What the reader must be able to do or decide after one read, as concrete
questions they should be able to answer.>

## Type and stance
<decision memo / market landscape / positioning / other>. <Recommend X, or
stay neutral and set out the trade-offs, with "what makes sense when" at the end.>

## Depth and form
<e.g. two-page core plus appendix. Where it is published. House template.>

## Out of scope
- <...>

## Glossary
- <term>: <meaning, as the reader would understand it>

## Standing instructions
<Every instruction from the user that applies to the whole document, with the
date. Added as they come in; never silently dropped.>
- 2026-12-10: <instruction in the user's words>
```

## facts.md

Each fact is one line starting with its ID in bold and its status in brackets.
IDs are `F` plus a number and never change or get reused, even if a fact is
deleted. Status is one of `verified`, `assumption` or `estimate`.

```markdown
# Facts: <document title>

- **F1** [verified] Companies House incorporation fee online: £100. Source: https://www.gov.uk/... (accessed 2026-12-10)
- **F2** [estimate] UK accounting for a pre-revenue Ltd: £900–£1,800 a year plus VAT, from the published prices of A, B and C. Sources: <url>, <url>, <url>
- **F3** [assumption] All three founders take no salary until <date>. Source: user, 2026-12-09

## Open questions
- **Q1** <what is unknown>. Matters because: <how the answer changes the reader's decision>. Resolve by: <the source or person that can answer it>.
```

An estimate says what it is built from. A range gives both ends and what it
covers. If a figure has no source, it goes under Open questions, not in the ledger.

## storyline.md

```markdown
# Storyline: <document title>

Governing thought: <one sentence>

## Reader questions
- R1 <question from the brief's test> -> S2
- R2 <...> -> S3, S4

## S1. <Plain heading as it will appear in the document>
- Job: <what this section does in the argument>
- Claim: <the one-sentence point the section makes>
- Facts: F1, F4, F7
- Format: prose | table | list | prose + table
- Budget: 200 words

## S2. <Heading>
...
```

The `## S<n>. <Heading>` lines, `Facts:` and `Budget:` are parsed. The heading
text after `S<n>.` must match the heading used in `draft.md`.

## draft.md

```markdown
# <Document title>

## <Heading of S1>
Prose citing facts inline [F1]. Several at once [F2][F4].

## <Heading of S2>
...
```

- Use `##` for storyline sections. Use `###` and deeper inside a section.
- Cite every fact the sentence relies on, right after the claim.
- Text before the first `##` (title, subtitle) is not checked against the storyline.
