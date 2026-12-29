#!/usr/bin/env python3
"""Generate practice/view.md - the human-readable mirror of what the practice has
learned - from practice/tracker.csv and practice/frameworks.md.

Deterministic on purpose: same rows, same view, byte for byte (no generation
timestamp - the view is dated by its newest row). Honest at small n on purpose: a
finding type or sector with fewer than MIN_ROWS surviving rows gets no percentage,
only its counts and a plain sentence - the visible twin of the calibration formula's
shrinkage term. The view derives from client-named rows, so it is gitignored beside
the tracker and never leaves the machine.
"""

import argparse
import csv
import re
import sys
from pathlib import Path

HEADER = ["recorded_on", "client", "sector", "size_band", "engagement_type",
          "option", "finding_slug", "finding_type", "claim_strength", "outcome",
          "pushback", "notes"]
OUTCOMES = ("accepted", "modified", "rejected", "missed")
MIN_ROWS = 3      # below this, a type or sector gets no percentage
EARLY_VIEW = 10   # below this, the whole view carries the early banner
SUPERSEDES = re.compile(r"^supersedes (\S+) (\S+)")
# frameworks.md's live calibration row, same shape test_calibration_rule.py reads.
LIVE_ROW = re.compile(r"^\| `?([a-z-]+)`? \| (\d+) \| \d+ \| \d+ \| \d+ \| \d+ \| ([+\u2212-]\d+) \|$", re.M)


def read_rows(tracker: Path):
    """Rows with supersessions resolved: a row whose notes begins
    `supersedes <recorded_on> <finding_slug>` excludes every earlier row matching
    that key, and counts once itself. Ambiguous keys are reported, not guessed."""
    if not tracker.exists():
        return None, []
    with tracker.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            sys.exit(f"practice_view: {tracker} header is not the tracker's: {reader.fieldnames}")
        rows = list(reader)
    notes_of = lambda r: (r.get("notes") or "").strip()  # noqa: E731
    dead, ambiguous = set(), []
    for r in rows:
        m = SUPERSEDES.match(notes_of(r))
        if not m:
            continue
        key_date, key_slug = m.group(1), m.group(2)
        matches = [i for i, s in enumerate(rows)
                   if s is not r and s["recorded_on"] == key_date
                   and s["finding_slug"] == key_slug and not SUPERSEDES.match(notes_of(s))]
        if len(matches) > 1:
            ambiguous.append(f"{key_date} {key_slug} ({len(matches)} rows match)")
        dead.update(matches)
    return [r for i, r in enumerate(rows) if i not in dead], ambiguous


def counts_by(rows, field):
    out = {}
    for r in rows:
        bucket = out.setdefault(r[field], dict.fromkeys(OUTCOMES, 0))
        if r["outcome"] in bucket:
            bucket[r["outcome"]] += 1
    return dict(sorted(out.items()))


def outcome_line(name, c):
    decided = c["accepted"] + c["modified"] + c["rejected"]
    total = decided + c["missed"]
    line = (f"- **{name}** — {total} row(s): {c['accepted']} accepted, "
            f"{c['modified']} modified, {c['rejected']} rejected, {c['missed']} missed")
    if decided >= MIN_ROWS:
        rate = 100 * (c["accepted"] + c["modified"]) / decided
        line += f" — {rate:.0f}% of decided rows landed"
    else:
        line += " — too few rows to mean anything yet"
    return line


def calibration_section(frameworks: Path, by_type):
    if not frameworks.exists():
        return ["`practice/frameworks.md` not found — no calibration to show."]
    text = frameworks.read_text(encoding="utf-8")
    lines = []
    stale = False
    table = {m.group(1): (int(m.group(2)), m.group(3)) for m in LIVE_ROW.finditer(text)}
    for ftype, (rows_in_table, adj) in sorted(table.items()):
        lines.append(f"- `{ftype}`: adjustment {adj}, earned by {rows_in_table} row(s)")
        have = by_type.get(ftype)
        if have and sum(have.values()) != rows_in_table:
            stale = True
    for ftype in by_type:
        if ftype not in table:
            stale = True
    if not table:
        lines.append("No calibration rows yet — `/setup frameworks` writes them from the tracker.")
    if stale:
        lines.append("")
        lines.append("**The calibration table predates the tracker's newest rows — run "
                     "`/setup frameworks` to propose the update.**")
    return lines


def build_view(rows, ambiguous, frameworks: Path) -> str:
    out = ["# The practice, so far", ""]
    if rows is None:
        out += ["No `practice/tracker.csv` yet. The view has nothing to mirror: run an "
                "engagement through `/outcome` and return.", ""]
        return "\n".join(out)
    if not rows:
        out += ["The tracker exists but holds no rows yet. Run `/outcome` after an "
                "engagement decides, and return.", ""]
        return "\n".join(out)
    latest = max(r["recorded_on"] for r in rows)
    clients = sorted({r["client"] for r in rows})
    sectors = sorted({r["sector"] for r in rows})
    out += [f"{len(rows)} surviving row(s) across {len(clients)} engagement(s) and "
            f"{len(sectors)} sector(s); newest row {latest}.", ""]
    if len(rows) < EARLY_VIEW:
        out += ["> **Early view.** Fewer than 10 rows: everything below is anecdote, "
                "not pattern. The practice is still earning its first opinions.", ""]
    if ambiguous:
        out += ["> **Ambiguous supersession key(s)**: " + "; ".join(ambiguous) +
                " — every matching row was excluded rather than guessed between.", ""]
    by_type = counts_by(rows, "finding_type")
    out += ["## By finding type", ""]
    out += [outcome_line(t, c) for t, c in by_type.items()]
    out += ["", "## Calibration now in force", ""]
    out += calibration_section(frameworks, by_type)
    missed = [r for r in rows if r["outcome"] == "missed"]
    out += ["", "## What the practice missed", ""]
    if missed:
        out += [f"- {r['recorded_on']} · `{r['client']}` · `{r['finding_slug']}` "
                f"({r['finding_type']}) — {r['notes'] or 'no note'}" for r in missed]
        out += ["", "A missed cause is the practice's most expensive error class: the "
                "answer was in the data and triage dropped it."]
    else:
        out += ["No missed causes on record. Either triage is holding, or `/outcome`'s "
                "closing question is being answered too kindly."]
    out += ["", "## By sector", ""]
    out += [outcome_line(s, c) for s, c in counts_by(rows, "sector").items()]
    out += ["", "---", "",
            "This view mirrors your own tracker rows and nothing else. It is not a "
            "benchmark, and at this size it is not statistics — it is a memory aid "
            "with honest labels.", ""]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--tracker", type=Path, default=Path("practice/tracker.csv"))
    p.add_argument("--frameworks", type=Path, default=Path("practice/frameworks.md"))
    p.add_argument("--out", type=Path, default=Path("practice/view.md"))
    a = p.parse_args()
    rows, ambiguous = read_rows(a.tracker)
    view = build_view(rows, ambiguous, a.frameworks)
    a.out.write_text(view, encoding="utf-8")
    n = len(rows) if rows else 0
    print(f"practice_view: wrote {a.out} ({n} surviving row(s))")


if __name__ == "__main__":
    main()
