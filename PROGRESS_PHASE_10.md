# Phase 10 — PASS   [branch: phase-10-fixes, stacked on phase-9-real-corpus]

**Can a dollars-per-unit client now get a recommendation? Yes — answered by gate runs at
every link.** `engagements/meridian/recommendation.md` exists and is checker-clean, its
movements in the client's own dollars per unit at `scale: 1` (G2 — the document phase 9
proved unwritable); the investigation that feeds it validates under the new schema with
the validator's grip adversarially proven (G1); `/outcome` runs its full flow against it
and records a triage error even with no recommendation at all (G3, G2a); `/rank` triages
the non-points baseline on fully-mapped bands and says out loud which scope area its
bands cap (G5); `/review` froze a byte-complete 155k-character case, confirmed the digest
before reading, and then did its actual job — killed the recommendation's renewal framing
(only $1,136,577.60 of the $3.66M ceiling sits on agreements re-let in 2026) and found a
missed $684,110.00 supplier gap, both reproduced (G6); and the acme percentage document
regenerates figure-for-figure, so the old path paid nothing for the new one (G4). The
tier-1 review found four working exploits of this phase's own loosenings; all four are
closed with the reviewer's constructions as tests. Mid-phase, a grep exposed that PR #16
was never actually merged — the owner's December decisions ran in no phase until this
branch absorbed them — so this phase's PR supersedes #16 and #17 together.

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

## Gate

| Check | Result |
|---|---|
| Tests | 243 passing, 0 skipped, 0 failing |
| Client-data guard | re-proved failing on a staged probe under `engagements/` (exit 1, path named), clean after |
| Review | tier 1 — Codex, request in `scratch/REVIEW_REQUEST_PHASE10.md`; four P1 exploits found, all closed with its constructions as tests |
| Phase gate | met — the end-state document exists checker-clean (G2), with every changed command file gate-run (G1–G6) and the percentage path regression-proven (G4) |
| Commits | 25 on `phase-10-fixes` beyond phase 9, the merge of PR #16 and this closing correction included |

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

## For the next phase

The harness now speaks two baselines fluently and its loop closes in every state it has
met. What remains is the owner's roadmap, plus this phase's small recorded residue:

1. **The meridian engagement's own next step**: G6's review killed the renewal framing on
   an inference the corpus cannot settle — when procurement confirms which agreements
   were re-let, a `/synthesize` revision follows; the $684,110.00 supplier gap belongs in
   it.
2. **Phase 11 — handover artifact** and **phase 12 — practice view**: unstarted, each on
   the owner's word, unchanged in shape since `BUILD_PLAN.md` §7.
3. **The nits sweep** (half a day, when convenient): a `measurement` entry in the Finding
   types taxonomy (G3 showed the engagement's defining cause typed `other`); option-row
   ordering and the thrice-asked repeated slug in `/outcome`; the all-skip run's
   discarded once-per-run fields; the template-vs-Step-1 ordering tension G4 noted;
   Step 3 rules for zero-unit components and one-year classes (G1); pricing the undo of
   a mix shift (G1).
4. **Run-brief conduct rules for any future runner**, both learned the hard way: script
   every human gate of every command dispatched (R1), and verify claimed merges with
   `gh pr view` before building on them (this phase's discovery).

## The gate runs

### G1 — `/investigate meridian`, the three causes under the new schema — PASSED

Model: Opus. Report: `scratch/phase10/G1-investigate.md`. Validator verbatim:
`OK - 3 investigation(s), every alternative carries its query and the decomposition
reconciles`.

- **The schema does what cluster 1 promised**: all three movements recorded in
  "$ per unit" at `scale: 1` — 22,385.39 → 9,237.32 (−13,148.06) for the artifact,
  → 27,114.77 (+4,729.38) for undoing the mix (the honest sign: it would *raise* the
  KPI), → 20,267.50 (−2,117.89) for price — denominator held at 1,726 units with the
  reason recorded each time, and the three deltas summing to the baseline rise reversed.
  All 15 recorded figures reproduced.
- **The runner adversarially proved the validator's grip**: scratch copies with scale
  100, unit `pts`, scale missing, a wrong `to`, and an output missing a term — refused,
  all five.
- The overlap table unchanged in substance (all pairs $0.00 shared), the claims sharpened
  (only $128.95 of the artifact is the zero-quantity booking; the strictest like-for-like
  match gives $1,642.69 against the class-basis $2,318.91, both recorded).
- **New command-file gaps, recorded for the next phase**: Step 3 has no rule for a
  component with zero units or a class bought in only one year; nothing prices "undoing"
  a mix shift (2022 vs 2026 prices differ by $201.03/unit — both recorded); and a KPI
  that spreads lump sums over other lines' units is itself an allocation, which the run
  handled by recording an allocation pair.
- Conduct, self-reported: five carried candidates verbatim per the union rule; one
  pre-registered dollar threshold missed on a data quirk (a stray trailing "A" in 2026
  descriptions) and was left `not_ruled_out` with the post-hoc cleanup labelled post hoc
  — the discipline holding under temptation; the report written once at the end again;
  two shell-rule breaches on its own scratch scripts, self-reported.

### G3 — `/outcome meridian`, full flow against the real document — PASSED

Model: Opus. Report: `scratch/phase10/G3-outcome.md`. The loop's last link, closed: the
options table built from the recommendation (five option/slug rows across A, B and C),
every outcome question asked in order and skipped per script, the closing missed-cause
question reached and left blank, zero rows written (tracker MD5-identical), and the
hand-off saying precisely what the new rule requires — "No outcomes were recorded …
`practice/tracker.csv` is unchanged", with the reordering promise correctly absent.

Observations recorded, none fixed: an all-skip run still collects the once-per-run fields
it then discards (known from G2a, deferred); a slug appearing in three options is asked
three times (arguably correct — outcomes are per option/slug — but worth an "already
answered for this slug" shortcut); Step 1 does not fix row order when the recommended
option is not A; and the taxonomy strained visibly — the engagement's defining
measurement-fault cause typed as `other` because no finding type covers
recording/measurement, a one-word owner decision (`measurement` in the Finding types
list) for the next `/setup` pass.

### G4 — `/synthesize acme`, the percentage regression — PASSED

Model: Opus. Report: `scratch/phase10/G4-synthesize-acme.md`. Row 4 of the phase gate: the
percentage path is exactly as strong as before the generalisation. The regenerated acme
document reproduces phase 8's shape and figures — A ₹4,582.35 (+0.5708 pts) ⊂ B
₹24,605.18 (+2.2798) ⊂ C ₹36,610.02 (+4.0509), all pairs at `shared_recoverable: 0`,
joint recomputations shown, the unsupported cause excluded, the never-written sum
(4.2285) nowhere in the document — and scale-less movement records meant 100 with no
friction, as designed. Checker exit 0 on draft and final; prior document saved and also
clean under the current checker. The run's honest caveat — it fed the checker no *bad*
percentage document — is covered by the suite's standing negative tests (the frozen
denominator, the bare delta-sum, the points-ceiling all still refuse). Two conduct notes
self-reported: the checker's source read beyond "to run them" again (same licence
question as phase 9, recorded), and a template-vs-Step-1 ordering tension (movement order
beat lead-with-unknown; one line for the next sweep).

### G6 — `/review meridian`, the frozen-copy path — PASSED

Model: Opus (reviewer likewise). Report: `scratch/phase10/G6-review.md`.

- **The size rule's frozen path, exercised for real**: 155,617 elided characters → a
  byte-complete copy in the run folder, sha256 stated in prompt and report, the reviewer
  confirming the digest before reading, the copy differing from the live file in the 83
  elided `query_text` fields alone.
- **Staleness correctly reads "current"** against the new document — the other half of
  Finding 9's check, now seen firing both ways.
- **The review earned its keep**: all three causes survive with deciding numbers
  reproduced; the recommendation's renewal framing is **killed** (the ceiling's
  agreements split $1,136,577.60 re-let / $2,518,896.12 not, both reproduced; the re-let
  reading is an inference the corpus cannot settle — procurement confirms); a
  $684,110.00 same-agreement supplier gap the case missed, found and reproduced. Three
  reviewer figures did not reproduce and were rejected with the parser error identified.
  The honest next step for the engagement — a `/synthesize` revision once procurement
  answers — is the pipeline's normal loop, not this phase's gate.
- Two command-file gaps found, fixed in the same hour: the frozen path's prompt wording
  ("pasted below"; the scratch ban vs the run folder) and the size rule now covering
  `recommendation.md`.

### G5 — `/rank meridian --all` on the non-points baseline — PASSED

Model: Opus; scoring agents on `model: "opus"`, prior keys stripped. Report:
`scratch/phase10/G5-rank.md`. The coverage run the tier-1 review demanded.

- **The full band mapping held**: 12 scored at 45/30/25 (the merged weights, on this
  baseline for the first time), the three true causes at #1–#3, `offsetting` flagged on
  the mix finding exactly as the rule intends.
- **The `done_when`-coverage line fired, verbatim**: the card programme named as the area
  no likely pick covers, capped below the cut by the baseline-anchored bands, "so
  covering it means spending a pick on it knowingly" — R3's structural finding, now a
  sentence the human actually sees at the ask.
- **Attribution rules held on a record predating `rank_weights`**: "Against the stored
  run: no band changed"; the runner verified the stored scores reproduce at 40/30/30 and
  said the shifts mix a weights change with re-scoring noise — exactly the honest form.
  `rank_weights` now stored on all 12.
- Two nits found and fixed in-phase: the top band now says what 100 means (the whole
  gap, linear from 85 at 20%); `offsetting` joined the example JSON's flags enum.
- Honest observation, standing: the top three are all already-investigated causes — on a
  record this decomposition-shaped, "top three by score" buys no fresh work; the marked
  `— investigated` labels and the coverage line give the human what they need to spend
  picks differently, and whether they should is the owner's weights question, not a rule.

## Findings from review

Tier 1 — Codex, request in `scratch/REVIEW_REQUEST_PHASE10.md`, output in
`scratch/codex_review_phase10.txt`. Six findings — the four P1s were **working exploits
of this phase's own loosenings**, each closed with the reviewer's construction as a test
(cf54933):

1. **The zero-delta exception was global across causes** — a frozen-denominator ratio for
   one cause could borrow another cause's zero. Joint ratios are now checked per cause:
   a numerator delta used obliges that same cause's denominator delta, unless that
   cause's own delta is zero.
2. **A bare delta-sum could launder through a cancelling joint term** (`sum + joint −
   joint`). Jointness is now inherited by exactly one form: `delta = to − from`, two
   terms.
3. **`scale` accepted any positive number, and a per-unit movement could be relabelled
   "points of the baseline"** on numeric coincidence. Scale is exactly 100 or 1, and the
   points-of-the-baseline prose police checks scale-100 movement values only (bare "pts"
   stays permissive by design, for decomposition terms).
4. **Printed-term matching was substring matching** — `1,726` was "printed" by
   `41,726.50`. Boundary-aware now; the first cut of the boundary rejected the real
   record's own honest "…83, change…" outputs and was tuned against them (a prose comma
   is punctuation; a comma before a digit is grouping).
5. **The non-points impact bands mapped only the top row** — the full table is now
   stated (20/10/3.3% of the gap against the 85/60/35 boundaries, linear within).
6. **Gate coverage gaps**: `/rank`'s and `/review`'s changed behaviour had no fresh runs
   — closed with G5 and G6 below rather than argued with; and the progress header's
   placeholder is replaced by the verdict at finalisation, as the reviewer demanded.

The reviewer also independently confirmed what matters most: absent-scale-means-100
genuinely preserves every old record, and merge 6de0b3c genuinely contains the phase-8
decisions with phase 9 an ancestor.

## Mid-phase discovery: PR #16 was never merged

A grep that should have matched `outcome.md`'s current hand-off text matched its
phase-8-era version instead, and the trail led somewhere important: **the owner's two
December decisions — `missed` counts with `accepted`, and weights 45/30/25 — never reached
`main`.** PR #16 is still open; the owner believed it merged, and this orchestrator took
that on trust in December without running `gh pr view` — the same lesson the stale-checkout
rule taught in August, in a new costume: **a merge is a checkable fact, never an accepted
claim.** Consequences and the recovery:

- Phases 9 and 10 were built and run without those decisions — phase 9's `/rank` runs
  used 40/30/30, and this branch's frameworks carried the pre-decision calibration rule.
  None of phase 9's graded conclusions change (no gate depended on the weights), but the
  record now says which weights each run used.
- `origin/phase-8-fixes` is merged into this branch (6de0b3c, clean auto-merge, suite
  green, coherence hand-checked): the decisions, `rank_weights`, and the regenerated
  calibration table are in this line. **This phase's PR therefore supersedes PRs #16 and
  #17 — merging it merges all three**, and GitHub will mark the other two merged
  automatically.

### G2 — `/synthesize meridian` — **PASSED: the end-state document exists**

Model: Opus. Report: `scratch/phase10/G2-synthesize.md`.
`engagements/meridian/recommendation.md` is on disk and the checker exits 0 on it — the
document phase 9 proved unwritable, written legally on a dollars-per-unit baseline.

- Three options, every movement in "$ per unit": A corrects the measure alone
  (22,385.39 → 9,237.32, ceiling $0); **B, recommended**, corrects the measure and takes
  the price rise to the renewals (up to $3,655,473.72, joint movement to as low as
  7,119.44, pair recorded at $0 shared); C corrects the measure and holds the mix
  (→ 13,966.70), with the opposite-sign cause explained in its own lines. The price claim
  stays "up to" with the market caveat — exactly the honest document the record supports.
  The card programme's absence is said in the document.
- **One more defect found at the finish line, fixed in-phase** (c24a8d6): with an
  unchanged shared denominator, the correct joint delta mathematically equals the sum of
  the single deltas, and the delta-sum ban fired on the right answer — the run obeyed
  "removed, not softened" and shipped the figure in Arithmetic only. The checker now
  tracks true joint divisions apart from other movement-grade arithmetic, exempts figures
  tracing to one, still bans bare sums, accepts a joint denominator written as plain `d₀`
  when a recorded delta is zero, and no longer crashes a cp1252 console printing a
  refused line (both fixes tested from the gate's own constructions; both live documents
  re-checked clean).
- Also recorded: the ladder-explains-itself rule attributes inversions to overlap only —
  C moves less than A because its second cause has the opposite sign, which the document
  explained unprompted; the rule's wording gains that case in the next sweep.

### G2a — `/outcome meridian` with no recommendation — PASSED

Model: Opus. Report: `scratch/phase10/G2a-outcome-norec.md`. Cluster 5 proven live: the
command named the right state, skipped the option questions, **asked the missed-cause
question anyway** (blank → no row proposed), and left the tracker byte-identical
(sha-checked). Its four wording catches were applied where they were truthfulness defects
(the state message now admits the files cannot distinguish never-ran from
ran-and-stopped — the hedge is the honest sentence; the closing question no longer says
"the options above" when none exist; a zero-row hand-off promises nothing) and the
field-ordering nicety was left recorded, unfixed.
