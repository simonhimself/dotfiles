#!/usr/bin/env python3
"""Mechanical checks for a me-business-docs working folder.

Checks only what a script can verify, so the agent doesn't have to judge its
own prose: fact coverage, unknown or lost fact IDs, uncited numbers, headings
against the storyline, and word budgets. File formats are described in
references/files.md.

Usage:
  check.py <folder>                         run the checks on <folder>/draft.md
  check.py <folder> --previous <file>       also compare with an earlier draft
  check.py <folder> --publish <out> [--sources]
                                            write a clean copy without fact IDs

Exit code 1 if there are errors (missing sections, unknown or lost fact IDs),
0 otherwise. Warnings never fail the run.
"""

import argparse
import re
import sys
from pathlib import Path

FACT_LINE = re.compile(r"^\s*[-*]\s*\*\*(F\d+)\*\*\s*\[(\w+)\]\s*(.*)$")
STORY_SECTION = re.compile(r"^##\s+S(\d+)\.\s+(.+?)\s*$")
FACTS_FIELD = re.compile(r"^\s*[-*]\s*Facts:\s*(.*)$", re.I)
BUDGET_FIELD = re.compile(r"^\s*[-*]\s*Budget:\s*~?(\d[\d,]*)", re.I)
DRAFT_SECTION = re.compile(r"^##\s+(?!#)(.+?)\s*$")
CITATION = re.compile(r"\[(F\d+)\]")
# A "number worth sourcing": currency amounts, percentages, or any figure with
# two or more digits (which includes years; dated claims need sources too).
NUMBER = re.compile(
    r"(?:[£$€]|CHF\s?|USD\s?|GBP\s?|EUR\s?)\d[\d,.]*\s?(?:k|m|bn|million|billion)?"
    r"|\d[\d,.]*\s?%"
    r"|(?<![\w.])\d{2,}[\d,.]*"
)
VALID_STATUS = {"verified", "assumption", "estimate"}


def norm(heading):
    """Compare headings case- and punctuation-insensitively."""
    return re.sub(r"[^a-z0-9]+", " ", heading.lower()).strip()


def parse_facts(path):
    facts, problems = {}, []
    if not path.exists():
        return facts, [f"missing {path.name}"]
    for n, line in enumerate(path.read_text().splitlines(), 1):
        m = FACT_LINE.match(line)
        if not m:
            continue
        fid, status, text = m.groups()
        if fid in facts:
            problems.append(f"{path.name}:{n}: duplicate ID {fid}")
        if status.lower() not in VALID_STATUS:
            problems.append(f"{path.name}:{n}: {fid} has status [{status}]; use verified, assumption or estimate")
        facts[fid] = {"status": status.lower(), "text": text.strip()}
    return facts, problems


def parse_storyline(path):
    sections = []
    if not path.exists():
        return sections
    current = None
    for line in path.read_text().splitlines():
        m = STORY_SECTION.match(line)
        if m:
            current = {"id": f"S{m.group(1)}", "heading": m.group(2), "facts": [], "budget": None}
            sections.append(current)
            continue
        if line.startswith("## "):
            current = None  # e.g. "## Reader questions"
            continue
        if current is None:
            continue
        m = FACTS_FIELD.match(line)
        if m:
            current["facts"] = re.findall(r"F\d+", m.group(1))
            continue
        m = BUDGET_FIELD.match(line)
        if m:
            current["budget"] = int(m.group(1).replace(",", ""))
    return sections


def split_sections(text):
    """Return [(heading, body)] for '## ' sections; text before the first is skipped."""
    sections, heading, body, in_fence = [], None, [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        m = None if in_fence else DRAFT_SECTION.match(line)
        if m:
            if heading is not None:
                sections.append((heading, "\n".join(body)))
            heading, body = m.group(1), []
        elif heading is not None:
            body.append(line)
    if heading is not None:
        sections.append((heading, "\n".join(body)))
    return sections


def word_count(text):
    text = CITATION.sub("", text)
    text = re.sub(r"^\s*\|?[\s:|-]+\|?\s*$", "", text, flags=re.M)  # table rules
    return len(re.findall(r"[A-Za-z0-9£$€%][\w'’£$€%.,/-]*", text))


def uncited_numbers(body):
    """Sentences or table rows that contain a number but no fact citation."""
    hits = []
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or re.match(r"^\|?[\s:|-]+\|?$", line):
            continue
        line = re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", line)  # list markers
        line = re.sub(r"\]\([^)]*\)", "]", line)  # link targets
        units = [line] if line.startswith("|") else re.split(r"(?<=[.!?])\s+(?=[A-Z(\"'“])", line)
        for unit in units:
            if NUMBER.search(CITATION.sub("", unit)) and not CITATION.search(unit):
                hits.append(unit if len(unit) <= 140 else unit[:137] + "...")
    return hits


def run_checks(folder, previous):
    errors, warnings, info = [], [], []
    facts, fact_problems = parse_facts(folder / "facts.md")
    errors += fact_problems
    story = parse_storyline(folder / "storyline.md")
    draft_path = folder / "draft.md"
    if not draft_path.exists():
        return [f"missing {draft_path}"], warnings, info
    draft_text = draft_path.read_text()
    draft = split_sections(draft_text)
    draft_by_heading = {norm(h): (h, b) for h, b in draft}

    # 1. Headings against the storyline
    if not story:
        warnings.append("storyline.md missing or has no '## S<n>. Heading' sections; section checks skipped")
    else:
        story_norm = [norm(s["heading"]) for s in story]
        draft_norm = [norm(h) for h, _ in draft]
        for s in story:
            if norm(s["heading"]) not in draft_by_heading:
                errors.append(f"{s['id']} '{s['heading']}' has no matching '## ' section in draft.md")
        for h, _ in draft:
            if norm(h) not in story_norm:
                warnings.append(f"draft section '{h}' is not in the storyline")
        common_story = [h for h in story_norm if h in draft_norm]
        common_draft = [h for h in draft_norm if h in story_norm]
        if common_story != common_draft:
            warnings.append("draft sections are in a different order from the storyline")

    # 2. Assigned facts present in their section, and budgets
    for s in story:
        match = draft_by_heading.get(norm(s["heading"]))
        if not match:
            continue
        _, body = match
        cited = set(CITATION.findall(body))
        missing = [f for f in s["facts"] if f not in cited]
        if missing:
            warnings.append(f"{s['id']} '{s['heading']}': assigned facts not cited: {', '.join(missing)}")
        if s["budget"]:
            words = word_count(body)
            if words > s["budget"] * 1.15:
                warnings.append(f"{s['id']} '{s['heading']}': {words} words, budget {s['budget']}")
            elif words < s["budget"] * 0.5:
                info.append(f"{s['id']} '{s['heading']}': {words} words, well under budget {s['budget']}")

    # 3. Cited IDs exist; facts never used
    all_cited = CITATION.findall(draft_text)
    unknown = sorted(set(all_cited) - set(facts), key=lambda x: int(x[1:]))
    if unknown:
        errors.append(f"cited but not in facts.md: {', '.join(unknown)}")
    unused = sorted(set(facts) - set(all_cited), key=lambda x: int(x[1:]))
    if unused:
        info.append(f"facts not cited anywhere: {', '.join(unused)}")
    soft = sorted({f for f in all_cited if facts.get(f, {}).get("status") in ("assumption", "estimate")},
                  key=lambda x: int(x[1:]))
    if soft:
        info.append(f"cites assumptions or estimates (check the text says so): {', '.join(soft)}")

    # 4. Numbers without a citation
    for h, body in draft:
        for hit in uncited_numbers(body):
            warnings.append(f"uncited number in '{h}': {hit}")

    # 5. Comparison with an earlier version
    if previous:
        prev_text = Path(previous).read_text()
        lost = sorted(set(CITATION.findall(prev_text)) - set(all_cited), key=lambda x: int(x[1:]))
        if lost:
            errors.append(f"facts cited in {Path(previous).name} but no longer cited: {', '.join(lost)}")
        prev = {norm(h): (h, b) for h, b in split_sections(prev_text)}
        changed, unchanged = [], []
        for h, body in draft:
            old = prev.get(norm(h))
            if old is None:
                changed.append(f"{h} (new)")
            elif old[1].strip() != body.strip():
                changed.append(f"{h} ({word_count(old[1])} -> {word_count(body)} words)")
            else:
                unchanged.append(h)
        removed = [v[0] for k, v in prev.items() if k not in draft_by_heading]
        info.append("changed sections: " + ("; ".join(changed) if changed else "none"))
        info.append(f"unchanged sections: {len(unchanged)}")
        if removed:
            warnings.append(f"sections removed since {Path(previous).name}: {', '.join(removed)}")

    info.append(f"total words (excluding fact IDs): {word_count(draft_text)}")
    return errors, warnings, info


def publish(folder, out, with_sources):
    facts, _ = parse_facts(folder / "facts.md")
    text = (folder / "draft.md").read_text()
    if not with_sources:
        clean = re.sub(r"\s?(?:\[F\d+\])+", "", text)
    else:
        order = []

        def number(match):
            ids = CITATION.findall(match.group(0))
            marks = []
            for fid in ids:
                if fid not in order:
                    order.append(fid)
                marks.append(str(order.index(fid) + 1))
            return "[" + ", ".join(dict.fromkeys(marks)) + "]"

        clean = re.sub(r"(?:\[F\d+\])+", number, text)
        lines = ["", "## Sources", ""]
        for i, fid in enumerate(order, 1):
            fact = facts.get(fid, {"text": f"{fid} (not in facts.md)"})["text"]
            src = re.split(r"\bSources?:\s*", fact, maxsplit=1)
            lines.append(f"{i}. {src[1] if len(src) > 1 else fact}")
        clean = clean.rstrip() + "\n" + "\n".join(lines) + "\n"
    Path(out).write_text(clean)
    print(f"wrote {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--previous", help="an earlier draft to compare against")
    ap.add_argument("--publish", metavar="OUT", help="write a clean copy without fact IDs")
    ap.add_argument("--sources", action="store_true", help="with --publish: numbered source list")
    args = ap.parse_args()

    if args.publish:
        publish(args.folder, args.publish, args.sources)
        return 0

    errors, warnings, info = run_checks(args.folder, args.previous)
    for label, items in (("ERROR", errors), ("WARN", warnings), ("INFO", info)):
        for item in items:
            print(f"{label}: {item}")
    if not errors and not warnings:
        print("OK: no problems found")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
