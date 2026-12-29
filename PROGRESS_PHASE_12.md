# Phase 12 — PASS   [branch: phase-12-practice-view]

**Can a user see what their practice has learned, and is the view honest when the
answer is "almost nothing yet"? Yes — answered by G1 on the real five-row tracker.**
The view led with the early banner, labelled every line "too few rows to mean anything
yet", refused every percentage, surfaced the one missed cause, and correctly flagged
that the calibration table does not match the tracker's newest rows — and the
presenting command stayed inside its fence: exactly three pointers, zero
interpretation, with the runner recording the interpretations it declined. The tier-1
review held the merge for two P1s (correction chains double-counting; the client-named
view uncovered by the guard — including a real `!fixtures/**` re-inclusion hole that
also affected the tracker) and four P2s; all applied with the reviewer's constructions
as pins. The pipeline's loop now closes for the human too: `/outcome` writes the
memory, `/setup` calibrates from it, `/rank` applies it — and `/practice` shows it.

## Gate

| Check | Result |
|---|---|
| Tests | 282 passing, 0 skipped, 0 failing |
| Gate run | G1: the thin case live, three pointers, no analysis, honest everywhere |
| Review | tier 1 — Codex (`gpt-6.2-sol`); 2 P1 + 4 P2 + 2 P3, all applied |
| Guard | extended: `practice/view.md`/`tracker.csv` refused at any nesting, allowlist or not; re-proved clean on 95 paths |
| Commits | micro — brief, tool, tests, command, pins, gate, review fixes, docs each their own |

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

## Findings from review

Tier 1 — Codex on `gpt-6.2-sol`. Request: `scratch/REVIEW_REQUEST_PHASE12.md`; output:
`scratch/codex_review_phase12.txt`. Verdict as delivered: **"Hold the merge for two
P1s."** All eight findings applied (576977c, 35a7ca9):

1. **P1 — corrections could not supersede corrections**: B corrects A, C corrects B
   left B *and* C counting, unmatched keys were silent, and later rows could be
   targets. The resolver now matches earlier rows only, corrections included; its
   three-row chain, the unmatched key and the backward-only rule are pins.
2. **P1 — the guard did not cover the new client-named artifact**, and the reviewer
   verified `!fixtures/**` re-includes file-level ignores — a hole that also exposed a
   nested `tracker.csv`. The guard now refuses `practice/view.md` and
   `practice/tracker.csv` at any nesting, corpus allowlist or not; the gitignore
   re-excludes them under `fixtures/`; both are REQUIRED_IGNORE_RULES.
3. **P2 — a one-for-one corrected outcome kept the calibration echo looking current**
   (row count unchanged, adjustment's basis flipped). All four outcome counts compare
   now, and the flag says "does not match", not "predates" — mismatch is all it knows.
4. **P2 — the table parser could silently drop valid rows** (a 0 adjustment needed a
   sign; the scan read the whole file). Section-scoped now, sign optional, duplicates
   reported, and the no-rows message names format drift as a possibility.
5. **P2 — a typo outcome vanished from breakdowns while counting in the headline** —
   now a named banner; "landed" is defined; the view states that calibration counts
   `missed` as evidence while the rate lines do not.
6. **P2 — the pointer conditions could be steered by client text** shaped like a
   banner. The tool now emits `pointer:` flags on stdout from its own state, and the
   command's conditions bind to those lines, never to the view's text.
7. **P3 — byte determinism was platform-local** → LF forced on every platform, pinned.
8. **P3 — the non-zero-exit wording claimed one diagnosis** → now covers any failure.

The reviewer's "what held up" list covered the one-artifact write, the no-analysis
fence, the untrusted-data treatment, the thin-case honesty and the test pins' coverage
of them. **Honest gate-coverage note**: G1 ran before these fixes; the fixed tool's
behaviour is bound by 11 new unit tests rather than a fresh gate run — the next
`/practice` run after an `/outcome` is that run.
