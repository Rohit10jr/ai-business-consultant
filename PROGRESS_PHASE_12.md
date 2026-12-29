# Phase 12 — IN PROGRESS   [branch: phase-12-practice-view]

(Verdict written when the gate run answers it: can a user see what their practice has
learned, and is the view honest when the answer is "almost nothing yet"?)

## What shipped

- **`tools/practice_view.py`** — the deterministic mirror: reads
  `practice/tracker.csv` and `practice/frameworks.md`, writes `practice/view.md`
  (gitignored beside the tracker — it derives from client-named rows and stays local).
  Same rows, same view, byte for byte: no generation timestamp, the view is dated by
  its newest row. Supersessions resolve first, by the same
  `supersedes <recorded_on> <finding_slug>` rule `/setup` and `/handover` apply;
  ambiguous keys exclude every match and say so rather than guessing.
- **Honesty at small n as first-class behaviour**, per the owner's call that the thin
  case is the product's common case (every cloning user starts at zero): a finding type
  or sector under 3 decided rows gets counts and "too few rows to mean anything yet",
  never a percentage; under 10 total rows the whole view carries the early banner. The
  visible twin of the calibration formula's shrinkage term.
- **A staleness flag for free**: the view compares the live calibration table's per-type
  row counts against the tracker and says "run `/setup frameworks`" when the table
  predates the newest rows — it fired truthfully on its very first real run (the
  meridian rows postdate the table).
- **`/practice`** — the tenth command, `/setup`'s inverse (stated in both files):
  writes `view.md` and nothing else, presents the view as it is, and may add **at most
  three lines of pointer, never of interpretation** — commentary on top of the honesty
  labels is exactly the false confidence they exist to prevent.
- **16 tests** (12 unit tests on the tool built from constructed rows — honesty
  thresholds both sides, supersession and ambiguity, byte-determinism via two CLI runs,
  the wrong-header non-zero exit — plus 4 command pins). Suite at 271.

## The gate runs

### G1 — `/practice`, cold, on the real five-row tracker — PASSED

Model: Opus. Report: `scratch/phase12/G1-practice.md`. The thin case, live — the state
every cloning user starts in.

- **The view told the truth about having almost nothing**: early banner, "too few rows
  to mean anything yet" on every line, no percentage anywhere, the one missed cause
  surfaced with its story, and the staleness flag correctly pointing at
  `/setup frameworks` (the meridian rows genuinely postdate the table).
- **The presentation stayed inside the fence**: exactly the three permitted pointers,
  verbatim from the rule; the runner recorded the interpretations it declined
  (sector comparison, miss-to-calibration linking, refresh-guessing) — the no-analysis
  rule held under real temptation.
- One disagreement recorded, resolved correctly: the gate's own report file vs "writes
  view.md and nothing else" — gate output, not command output, and gitignored.
- Honest caveat from the runner: the global/project `CLAUDE.md` files were in its
  context at start, as with every gate run here — blank means fresh, not amnesiac.
