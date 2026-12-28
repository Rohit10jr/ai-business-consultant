# Phase 10 — IN PROGRESS   [branch: phase-10-fixes, stacked on phase-9-real-corpus]

(Verdict written when the end-state gate run answers it. PR #17 was not yet merged when
the owner said start, so this branch stacks on phase 9's; its PR will show only its own
commits once #17 merges.)

## What shipped

- **Cluster 1 — the percentage-and-currency core** (94cb3e5): the movement record gains
  `scale` (100 = points, 1 = per-unit; absent means 100, so every acme record is
  untouched); the validator recomputes `from = scale × n ÷ d`, polices units per scale,
  and accepts integer-printed terms in `query_output`; `synthesize.md`'s joint formula
  carries the records' own scale; "not derivable — <why>" is legal and figure-free on
  Ceiling and Movement lines (any other figure-free line still fails) — R5's blocker
  dissolved; dollar figures are first-class in every scan, a sign before the currency
  mark binds, and prose grounds by magnitude with explicit signs binding (proven on
  meridian's own "lowered the KPI by $4,729.38"); both command files say money in the
  baseline's currency where they said rupees.
- **Cluster 2 — ceiling semantics** (4061ce7): causes order by effect on the baseline,
  never ceiling alone; zero/not-derivable ceilings have a stated place in options; a
  price ceiling never exceeds actual overpayment (both readings computed, smaller
  recorded).
- **Cluster 3 — triage on non-points baselines** (4061ce7): share-of-gap impact bands,
  stated to every scorer; unsigned impact with an `offsetting` flag; uncovered
  `done_when` areas said under the ask.
- **Cluster 4 — checker blind spots**: closed inside cluster 1 (the dollar-prefix and
  sign work are one mechanism).
- **Cluster 5 — loop closure** (4061ce7): `/outcome`'s refusal names which
  no-recommendation state it is, and the missed-cause question runs anyway — only
  `missed` rows writable in that state.
- **Cluster 6 — the sweep** (4061ce7): `preflight_csv.py` recognises ISO timestamps
  (proven on the real export's 57,796 de-duplicated rows); `/review`'s size rule —
  verbatim to ~50k characters, a frozen byte-complete copy with sha256 beyond, never a
  hand-condensed transcription; pre-answered candidates labelled confirmation tests.
- Also: the snapshot digest pin corrected to the git-canonical bytes (67b726a) after the
  pin test caught my own staging-order mistake — the raw was normalised to LF one commit
  before its `.gitattributes` existed; content equivalence proven by the unchanged export
  digest.

## Disposition of the phase-9 clusters

| Cluster / finding | Disposition |
|---|---|
| 1. Movement schema percentage-shaped (R4-1, R5-1..4) | **fixed** — 94cb3e5; end-state gate below |
| 1. Currency from the baseline, not the template (review-5) | **fixed** — 94cb3e5 |
| 2. "Large metric effect, no cash" has no home (R5-6) | **fixed** — 94cb3e5/4061ce7 |
| 2. Unsized cause in an option (R5-7) | **fixed** — 94cb3e5 (ceiling bullet) |
| 2. Ceiling ordering buries the explaining cause (R5-5) | **fixed** — 4061ce7 |
| 2. Step-6 literal reading exceeds overpayment (R4-3) | **fixed** — 4061ce7 |
| 3. Impact bands assume points (R3-1) | **fixed** — 4061ce7 |
| 3. No rule for offsetting effects (R3-2) | **fixed** — 4061ce7 (`offsetting` flag) |
| 3. Scope areas capped below the cut unsaid (R3-3) | **fixed** — 4061ce7 (sanity-check line) |
| 4. "-$464.29" reads positive (review) | **fixed** — 94cb3e5, test from the construction |
| 4. "$9,999,999" invisible in prose (review) | **fixed** — 94cb3e5 |
| 5. Refusal cannot name its case (R7-1) | **fixed** — 4061ce7 |
| 5. Missed cause unreachable without a recommendation (R7-2) | **fixed** — 4061ce7 |
| 6. preflight blind to ISO timestamps (R2) | **fixed** — 4061ce7 |
| 6. review verbatim-at-scale (R6) | **fixed** — 4061ce7 (the size rule) |
| 6. Pre-registration preload (R4-2) | **fixed** — 4061ce7 (confirmation-test label) |
| 6. `/scope` gate scripting (R1) | **deferred by design** — an orchestration rule for every future run brief, not a command-file change; recorded here and in the phase-9 record |
| Mix magnitude classing-sensitivity (R4-4) | **no change needed** — phase 8's stated-base rule already covers it; the run stated its base and bounds |

## The gate runs

(Appended as each is graded.)
