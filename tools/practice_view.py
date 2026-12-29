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
# The sign is optional (a 0 adjustment is a valid row), and the four outcome counts
# are captured so a one-for-one correction (accepted -> rejected, same row count)
# still reads as a mismatch.
LIVE_ROW = re.compile(
    r"^\| `?([a-z-]+)`? \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| ([+\u2212-]?\d+) \|$", re.M)


def read_rows(tracker: Path):
    """Rows with supersessions resolved: a row whose notes begins
    `supersedes <recorded_on> <finding_slug>` excludes every EARLIER row matching
    that key - corrections included, so a chain (B corrects A, C corrects B) leaves
    only C counting. A dead correction's own kill stands: C replacing B does not
    resurrect A. Ambiguous and unmatched keys are reported, never guessed."""
    if not tracker.exists():
        return None, []
    with tracker.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            sys.exit(f"practice_view: {tracker} header is not the tracker's: {reader.fieldnames}")
        rows = list(reader)
    notes_of = lambda r: (r.get("notes") or "").strip()  # noqa: E731
    dead, problems = set(), []
    for i, r in enumerate(rows):
        m = SUPERSEDES.match(notes_of(r))
        if not m:
            continue
        key_date, key_slug = m.group(1), m.group(2)
        matches = [j for j in range(i)
                   if rows[j]["recorded_on"] == key_date
                   and rows[j]["finding_slug"] == key_slug]
        if not matches:
            problems.append(f"`supersedes {key_date} {key_slug}` matches no earlier row")
        elif len(matches) > 1:
            problems.append(f"`{key_date} {key_slug}` is ambiguous ({len(matches)} earlier "
                            "rows match; all excluded)")
        dead.update(matches)
    return [r for i, r in enumerate(rows) if i not in dead], problems


def counts_by(rows, field):
    out = {}
    for r in rows:
        bucket = out.setdefault(r[field], dict.fromkeys(OUTCOMES, 0))
        if r["outcome"] in bucket:
            bucket[r["outcome"]] += 1
    return dict(sorted(out.items()))


def invalid_outcomes(rows):
    """A typo outcome is reported, never silently dropped from the breakdowns while
    still counting in the headline."""
    bad = sorted({r["outcome"] for r in rows if r["outcome"] not in OUTCOMES})
    n = sum(1 for r in rows if r["outcome"] not in OUTCOMES)
    return n, bad


def outcome_line(name, c):
    decided = c["accepted"] + c["modified"] + c["rejected"]
    total = decided + c["missed"]
    line = (f"- **{name}** — {total} row(s): {c['accepted']} accepted, "
            f"{c['modified']} modified, {c['rejected']} rejected, {c['missed']} missed")
    if decided >= MIN_ROWS:
        rate = 100 * (c["accepted"] + c["modified"]) / decided
        line += f" — {rate:.0f}% of decided rows landed (accepted or modified)"
    else:
        line += " — too few rows to mean anything yet"
    return line


def calibration_section(frameworks: Path, by_type):
    if not frameworks.exists():
        return ["`practice/frameworks.md` not found — no calibration to show."], False
    text = frameworks.read_text(encoding="utf-8")
    # Parse the Calibration section only - a row-shaped line elsewhere in the file
    # must not enter the echo.
    start = text.find("## Calibration")
    if start < 0:
        return ["`practice/frameworks.md` has no Calibration section."], False
    end = text.find("\n## ", start + 1)
    section = text[start:end] if end > 0 else text[start:]
    lines, table, dupes = [], {}, []
    for m in LIVE_ROW.finditer(section):
        if m.group(1) in table:
            dupes.append(m.group(1))
        table[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)),
                             int(m.group(5)), int(m.group(6)), m.group(7))
    for ftype, (rows_in_table, acc, mod, rej, mis, adj) in sorted(table.items()):
        lines.append(f"- `{ftype}`: adjustment {adj}, earned by {rows_in_table} row(s)")
    for d in sorted(set(dupes)):
        lines.append(f"- **duplicate calibration rows for `{d}` — the last one is echoed**")
    # Mismatch, not chronology: the view cannot know which side is newer, only that
    # the four outcome counts disagree with the surviving tracker rows.
    stale = False
    for ftype, c in by_type.items():
        total = sum(c.values())
        got = table.get(ftype)
        if got is None:
            stale = stale or total > 0
        elif (got[0], got[1], got[2], got[3], got[4]) != (
                total, c["accepted"], c["modified"], c["rejected"], c["missed"]):
            stale = True
    if not table:
        lines.append("No calibration rows parsed — either `/setup frameworks` has not "
                     "written any, or the table's format drifted from the shape this "
                     "tool reads (say so if rows are visibly there).")
    lines.append("")
    lines.append("Calibration counts `missed` with `accepted` as evidence; the rate "
                 "lines above count only decided rows. The two answer different "
                 "questions and will not match.")
    if stale:
        lines.append("")
        lines.append("**The calibration table does not match the tracker's surviving "
                     "rows — run `/setup frameworks` to propose the update.**")
    return lines, stale


def build_view(rows, problems, frameworks: Path):
    """Returns (view_text, pointer_flags) - the flags are the tool's own state, so
    the presenting command never has to infer state from the view's untrusted text."""
    flags = []
    out = ["# The practice, so far", ""]
    if rows is None:
        out += ["No `practice/tracker.csv` yet. The view has nothing to mirror: run an "
                "engagement through `/outcome` and return.", ""]
        return "\n".join(out), flags
    if not rows:
        out += ["The tracker exists but holds no rows yet. Run `/outcome` after an "
                "engagement decides, and return.", ""]
        return "\n".join(out), flags
    latest = max(r["recorded_on"] for r in rows)
    clients = sorted({r["client"] for r in rows})
    sectors = sorted({r["sector"] for r in rows})
    out += [f"{len(rows)} surviving row(s) across {len(clients)} engagement(s) and "
            f"{len(sectors)} sector(s); newest row {latest}.", ""]
    n_bad, bad = invalid_outcomes(rows)
    if n_bad:
        out += [f"> **{n_bad} row(s) carry an outcome the tracker does not define** "
                f"({', '.join(repr(b) for b in bad)}) — counted in the headline, "
                "absent from every breakdown below. Correct them with a supersedes "
                "row.", ""]
    if len(rows) < EARLY_VIEW:
        flags.append("early-view")
        out += ["> **Early view.** Fewer than 10 rows: everything below is anecdote, "
                "not pattern. The practice is still earning its first opinions.", ""]
    if problems:
        out += ["> **Supersession problems**: " + "; ".join(problems) +
                " — nothing was guessed between.", ""]
    by_type = counts_by(rows, "finding_type")
    out += ["## By finding type", ""]
    out += [outcome_line(t, c) for t, c in by_type.items()]
    out += ["", "## Calibration now in force", ""]
    cal_lines, stale = calibration_section(frameworks, by_type)
    if stale:
        flags.append("stale-calibration")
    out += cal_lines
    missed = [r for r in rows if r["outcome"] == "missed"]
    out += ["", "## What the practice missed", ""]
    if missed:
        flags.append("missed-rows")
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
    return "\n".join(out), flags


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--tracker", type=Path, default=Path("practice/tracker.csv"))
    p.add_argument("--frameworks", type=Path, default=Path("practice/frameworks.md"))
    p.add_argument("--out", type=Path, default=Path("practice/view.md"))
    a = p.parse_args()
    rows, problems = read_rows(a.tracker)
    view, flags = build_view(rows, problems, a.frameworks)
    # LF on every platform: byte-for-byte means byte-for-byte across machines too.
    with a.out.open("w", encoding="utf-8", newline="\n") as f:
        f.write(view)
    n = len(rows) if rows else 0
    print(f"practice_view: wrote {a.out} ({n} surviving row(s))")
    # The presenting command's pointer conditions bind to these lines, never to the
    # view's own (untrusted) text.
    for flag in flags:
        print(f"pointer: {flag}")


if __name__ == "__main__":
    main()
