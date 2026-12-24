---
name: me-business-docs
description: Workflow for writing or reworking a substantial business document with the user, such as a decision memo, market research or landscape, positioning or thesis doc, proposal, plan or report. Use when the user asks to write, draft, restructure or substantially rewrite one, or to turn research into a document. Not for emails, chat messages or short notes.
---

# Business documents: brief, facts, storyline, then prose

Agent-written business documents usually fail in the same ways. The argument
is never decided, so the structure wanders. Facts live only in the prose, so
every rewrite loses some of them. Each piece of feedback triggers a
whole-document rewrite that fixes one complaint and creates the next, so the
document swings between too long and too short, too dense and too simple.
Research on report-writing agents finds that each full revision breaks or
drops a fifth or more of what was already right.

This workflow avoids that. It fixes the purpose and the argument in short
files that are cheap to change, keeps facts in a ledger outside the prose,
writes prose only after the argument is agreed, and edits only what was asked
for. The user decides what the document argues and judges whether it is good.
You do the research, the drafting and the bookkeeping.

## Working files

Keep one folder per document, by default `docs-work/<short-name>/` in the
current project, unless the user names another place:

| File | What it holds | Who changes it |
|---|---|---|
| `brief.md` | Reader, purpose, scope, depth, form, and every standing instruction the user gives | You, from the user's words; the user approves |
| `facts.md` | Every fact the document relies on, each with an ID and a source, plus open questions | Research only, never the drafting step |
| `storyline.md` | The argument: sections, the claim and job of each, which facts it uses, its format and length | You propose; the user approves |
| `draft.md` | The prose, with fact IDs cited inline like `[F12]` | Drafting and scoped edits |
| `versions/` | A copy of `draft.md` before every change | Automatic, before each edit |

The exact formats are in `references/files.md`. They matter because
`scripts/check.py` reads them.

The files are the memory of the work, not the conversation. Read them at the
start of every step, and write decisions into them as they are made. Long
chats degrade; a fresh session can pick up from the files.

## Stage 1: Brief

Interview the user before anything else. Ask what you need to know in one
numbered list they can answer in shorthand:

- Who reads it, and what they already know. Name the people or the role, and
  say what is new to them and what is not.
- What the reader should be able to do or decide after one read. This is the
  test the document has to pass, so make it concrete: "each founder can say
  what each option costs them personally and what would change their vote" is
  a test; "understand the options" is not.
- The document type, and whether it should recommend or stay neutral.
- Depth and length: a short core plus appendix, a full report, a one-pager.
- What is out of scope.
- Where it ends up (Google Doc, file, slides) and any house template.

Write the answers into `brief.md` and show it to the user. **Gate: don't
research or draft until the user has approved the brief.**

Approval means the user's own reply saying so. Don't fill open questions with
defaults, and don't mark the brief or the storyline approved yourself to keep
the work moving, even if a background result or another prompt wakes you while
you wait. Defaults are what produce generic documents. End your turn and wait;
waiting costs the user a minute, a wrong brief costs them the document.

The brief is also where feedback goes. When the user later says something that
applies to the whole document ("we need specific numbers", "this reads too
legal", "tables only where we compare things"), add it to the brief's standing
instructions before acting on it. That way the next edit can't undo it. If a new
instruction conflicts with an earlier one, point out the conflict and ask which
holds, rather than swinging to the new one.

## Stage 2: Facts

Gather the evidence into `facts.md`, not into prose. Each fact is one checkable
statement with its value, its source and a status: verified, assumption, or
estimate. Use subagents for research if that helps, but have them return
ledger entries, not paragraphs.

Precision belongs here. A number is a figure or a range taken from a named
source, and the entry says what the range covers. If no source supports a
number, it is an open question, not an estimate you make up.

When something is unknown, record it as an open question that says what is
unknown, why it matters to the reader's decision, and what would answer it.
If a public primary source can answer it (a statute, a published price, a
filing, an official guide), go and find it rather than leaving it open.

## Stage 3: Storyline

Pick the template for the document type from `references/`. Use it as a
starting point, not a form to fill in:

- `decision-memo.md`: choosing between options, including legal, tax and
  financial decisions for non-specialists.
- `market-landscape.md`: what is happening in a market, who does what, what is
  unsolved.
- `positioning-thesis.md`: why a product wins, for whom, against what.
- For anything else, build the storyline from the brief's test directly.

Write `storyline.md`. Order the sections by the questions the reader needs
answered, in the order they need them. Don't follow the order the research was
done in, or the structure of a source such as a statute, a report or the fact
ledger. Writers fall back on that order even when they know what the reader
needs (Linda Flower calls it "writer-based prose"). It is the most common reason
a document is hard to follow.

The storyline contains:

- The governing thought: the one-sentence answer the document gives, or for a
  neutral document the one-sentence framing of the choice.
- The reader questions from the brief's test, each mapped to the section that
  answers it.
- For each section: a plain heading, its job in the argument, the claim it
  makes, the fact IDs it uses, its format (prose, table, list) and a word
  budget. Choose the format from the shape of the content. Comparisons of
  several items on the same attributes are tables; sequences are numbered;
  reasoning is prose.

Then show the user only the headings and the one-line claims, so they can see
whether the argument holds before reading any prose. **Gate: don't draft until
the user has approved the storyline.** Changing the argument here costs
minutes. Changing it after drafting costs a rewrite.

## Stage 4: Draft

Draft in one session, section by section in storyline order, with the brief,
the full storyline and the sections already written in view. Keep the drafting
in one model and one session for the whole document; handing sections to
different writers gives each section a different voice.

For each section, do the job the storyline gives it, using its facts, cite them
as `[F12]`, and stay within its budget. Use the terms the brief and the
reader's field use. Don't coin labels for your own ideas. If a concept needs a
name the reader wouldn't know, define it once where it first appears.

When every section is drafted, run the checks:

```bash
python3 ~/.agents/skills/me-business-docs/scripts/check.py docs-work/<short-name>
```

The script checks what a script can check:
- every fact the storyline assigns appears in its section
- every cited ID exists in the ledger
- numbers that have no citation
- facts that were cited in the previous version but are now missing
- section headings against the storyline
- word counts against the budgets

Fix what it reports, then give the draft to the user.

## Stage 5: Feedback and edits

The user judges the draft. Don't grade your own prose or run open-ended
"improve it" passes; your sense of what reads well is not the measure here.

Sort each piece of feedback before acting on it:

1. **About the whole document** (reader, depth, tone, precision, format
   policy). Add it to `brief.md`, then work out which sections it affects and
   tell the user before changing them.
2. **About the argument** (order, a missing or redundant section, a claim
   that doesn't follow). Change `storyline.md`, show the change, then redraft
   only the affected sections.
3. **About a passage.** Edit that passage only.

Edit in place, never by regenerating the document. Before each change, copy
`draft.md` into `versions/` with a timestamp. After it, run `check.py` with
`--previous` pointing at that copy, and tell the user what changed and what was
left alone. Leave unchanged text exactly as it was, word for word. If the user
edits the document directly, their wording wins. Pull their version back into
`draft.md` before making further changes.

## Reworking an existing document

When asked to improve a document that already exists, don't start by
rewriting it. First reconstruct its files:
- a brief, by asking the user what the document is for
- a ledger of the facts it contains, so none get lost
- a storyline of what it actually argues, section by section

Show the user the storyline next to what the brief needs. The real problems
usually show up there: a missing question, sections in the wrong order, an
argument that doesn't follow. Agree changes at that level. Then edit or redraft
only the affected sections, as in Stage 5.

## Publishing

`draft.md` stays the source of truth. To publish, produce a clean copy:

```bash
python3 ~/.agents/skills/me-business-docs/scripts/check.py docs-work/<short-name> --publish out.md [--sources]
```

This strips the fact IDs. With `--sources`, it adds a numbered source list
from the ledger. Upload that copy with the relevant integration, such as the
gog-docs skill for Google Docs. Read the published document back to confirm
that headings, tables and lists came through. Later edits go into `draft.md`
first and are then applied to the published document.
