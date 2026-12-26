# Phase 8 — IN PROGRESS   [branch: phase-8-fixes]

(Verdict and the opening paragraph are written when the gate runs finish; nothing above
this line is final until the header says PASS, FAILED or STOPPED.)

## What shipped

- `tools/check_recommendation.py`: magnitude matching — a recorded negative figure
  grounds its own quotation; comma-grouped figures read whole; a movement figure is a
  token with a decimal point or its own unit, not every digit on the line (Findings 24,
  25). The frozen-denominator docstring example is de-Acme'd.
- `tools/validate_findings.py`: missing keys no longer end an entry's audit — one refusal
  is the whole work order (Finding 7); overlap pairs require `shared_recoverable` and
  `basis` (Findings 21/29); ranked findings require the full calibration record, with the
  re-run named (Finding 18); tested counter-hypotheses require `threshold_from`
  (Finding 4).
- `.claude/commands/investigate.md`: the worked example is an invented client — the Acme
  answer key is out, and the lint refuses its return (Finding 2); overlap is measured in
  rupees, not rows (Findings 6/21/29); pre-registration is written blind, thresholds are
  derived, re-investigations reconcile by union after registering (Findings 4/26); the
  Step 7 validator gate has a stated way through the transitional state (Finding 1); a
  sign-flipping supported alternative forces `partial` (Finding 3); decompositions name
  their base (Finding 5); the overlap trigger covers a single-slug run on a populated
  record.
- `.claude/commands/synthesize.md`: combine on `shared_recoverable: 0`; single-cause
  sizing quotes one cause's ceiling and movement together; the ladder must explain
  itself; identical-figure causes are one lever (Findings 28/29/22/23); a validator
  refusal flags an existing stale recommendation (Finding 8); verbatim means
  character-for-character (Finding 11).
- `.claude/commands/rank.md`: ties break in a stated order and never cross the human's
  cut in silence (Finding 27); `--all` re-scores investigated findings (Findings 17/18);
  rounding is half away from zero (Finding 19); a `partial` second derivation has a
  rubric row (Finding 20); one line against the stored run reports cross-run band
  crossings (Finding 16); scoring agents never see prior `rank_*` keys (new, from this
  phase's own gate run).
- `.claude/commands/outcome.md`: the closing question — a triage error reaches the
  tracker as `option: none / outcome: missed` (Finding 30).
- `.claude/commands/setup.md`: aggregates and displays `missed` per type; the
  reweighting check is self-contained instead of pointing at a whitelisted-out file
  (Finding 15).
- `.claude/commands/review.md`: the staleness check before dispatch (Finding 9); a
  silent reviewer is replaced and Part 0 alone is never a review (Finding 10); the
  reviewer's own summary arithmetic reproduces or is removed (Finding 31).
- `practice/frameworks.md`: the calibration rule states what `missed` counts as
  (nothing, yet — visible, not weighted; the weighting is the owner's call).
- `practice/README.md`: documents the tracker schema that exists (Finding 14).
- `tests/`: 211 passing; every tool fix carries a test built from the finding's own
  construction that fails on the pre-phase-8 code; every command-file rule above is
  pinned in the lint.

## Gate

| Check | Result |
|---|---|
| Tests | (filled at phase end) |
| Client-data guard | (filled at phase end) |
| Review | (filled at phase end) |
| Phase gate | (filled at phase end) |
| Commits | (filled at phase end) |

## Disposition of the 31

Every finding from `PROGRESS_PHASE_7.md`: **fixed** (commit named), **resolved-by**
(another finding's fix covers it), or **deferred** (why, and what revives it).

| # | Finding, in one line | Disposition |
|---|---|---|
| 1 | single-slug `/investigate` deadlocks the validator on a stale sibling | **fixed** — fe44bd7's file, e5d7fc0: the transitional branch (prove own entries in a scratch copy, report with work orders) |
| 2 | `investigate.md:290` carries Acme's Supplier B answer key | **fixed** — b73c721: invented-client example; lint refuses the eleven Acme figures' return |
| 3 | `established` survives a sign-flipping supported alternative | **fixed** — e5d7fc0: such an alternative forces `partial`, convention named in the claim |
| 4 | two runs, two thresholds, two verdicts on one cause | **fixed** — 05ef2e9: `threshold_from` (derived, validator-enforced) + blind pre-registration |
| 5 | decomposition base unspecified; magnitudes move 1.7× | **fixed** — e5d7fc0: the base is the finding's own, named, alternatives noted |
| 6 | the joint-recomputation formula has never had a licensed use | **fixed** — af8e53b: the rupee-overlap gate makes disjoint-money pairs combinable; demonstrated in this phase's `/synthesize` gate run |
| 7 | the validator's refusal is an incomplete work order | **fixed** — bf9d0c3: all checks run on present keys; missing keys reported once |
| 8 | a stale, failing `recommendation.md` left in place unflagged | **fixed** — e5d7fc0: the refusal flags it in the same breath |
| 9 | `/review` never asks whether the document matches the record | **fixed** — e5d7fc0: the staleness check, before dispatch, with "stale" said out loud |
| 10 | `/review` has no branch for a silent reviewer | **fixed** — e5d7fc0: nudge once, then a fresh reviewer; Part 0 alone is never a review |
| 11 | "Claim, verbatim" was not verbatim | **fixed** — e5d7fc0: character-for-character, diffed before the checker runs |
| 12 | the frozen denominator inverted the exit-vs-repair comparison | **resolved-by** — phase 6 fix 1 + Findings 24/25's checker repairs; the document that carried it is superseded by the U7 engagement and this phase's re-runs |
| 13 | the `/setup` human gate was answered by the orchestrator | **deferred** — a brief-conduct rule, not a harness defect: phase 9's `TASK.md` must script `/setup`'s answers with the owner's own words |
| 14 | `practice/README.md` documents a dead tracker schema | **fixed** — e5d7fc0: the real columns, the `missed` vocabulary, the supersedes marker |
| 15 | `/setup` Step 3 checks against a file its whitelist forbids | **fixed** — e5d7fc0: the check is self-contained in the proposal |
| 16 | "Calibration moved" is silent on cross-run band crossings | **fixed** — e5d7fc0: one line against the stored run, cause attributed only when the table changed |
| 17 | three findings unreachable by any `/rank` invocation | **fixed** — 863a3d4: `--all` re-scores investigated findings; proven live in this phase's `/rank` gate run |
| 18 | calibrated and uncalibrated scores share one key | **fixed** — 863a3d4: validator refuses a ranked finding without the full calibration record, re-run named |
| 19 | rounding unspecified at a displayed .5 | **fixed** — 863a3d4: half away from zero, stated |
| 20 | no rubric row for `second_derivation: partial` | **fixed** — e5d7fc0: its own row, weighted by the agreeing part |
| 21 | `shared_rows: 0` unreachable on real data | **fixed** — af8e53b: the gate is `shared_recoverable: 0`, reachable exactly when money is disjoint |
| 22 | the overlap rule flattens the option spread | **resolved-by** — Finding 29's fix: disjoint-money causes combine, so A and B no longer collapse to one figure |
| 23 | no rule when two causes tie in every figure | **fixed** — af8e53b: two views of one lever — figure once, both slugs named, `known_to_client: false` cited |
| 24 | signs stripped before matching signed values | **fixed** — bf9d0c3: magnitude matching; the finding's own `-0.3390` construction is the test |
| 25 | `46,014.76` parses as `014.76` | **fixed** — bf9d0c3: grouped forms read whole; comma-lookbehind everywhere |
| 26 | alternatives reinvented every run; verdicts follow the set | **fixed** — 05ef2e9: union reconciliation after blind registration, differences named |
| 27 | a three-way tie silently dropped the answer | **fixed** — 863a3d4: stated tie order + the ask-when-a-tie-spans-the-cut rule; fired live in this phase's `/rank` gate run |
| 28 | doing more moves the margin less, unexplained | **fixed** — af8e53b: single-cause sizing quotes one cause whole; the ladder must explain itself |
| 29 | Option B under-sized 45% on disjoint causes | **fixed** — af8e53b: rupee overlap is the test; shared rows alone no longer forbid combining |
| 30 | the loop completes without recording the triage error | **fixed** — 863a3d4: the `missed` row; its calibration weight deliberately deferred (below) |
| 31 | the reviewer's closing figure does not reproduce | **fixed** — e5d7fc0: summary arithmetic reproduces or is removed |

## Decisions made

- **The overlap proxy is shared rupees, not P&L-line disjointness.** Line-disjointness
  would wrongly refuse two suppliers' return causes (same lines, disjoint rows); the
  rupee test asks the actual double-counting question and both of phase 7's hard cases
  come out right: U8's twin causes still refuse, U7's Option B combines.
- **`missed` is recorded, displayed, and not yet weighted.** Extending the calibration
  formula to triage errors changes what a score means; phase 6 spent a full review cycle
  on that formula's semantics. The rule file states `missed` counts as nothing, `/setup`
  shows the counts beside the table, and the weighting is a proposal for the owner —
  see "Blocked or deferred".
- **Schema transitions fail loud with a named way through.** `shared_recoverable`,
  `threshold_from` and the ranked-key set are required, not optional-when-present: a
  soft-optional key rots. Every refusal names the exact re-run that clears it, and
  Finding 1's transitional branch keeps the single-slug case honest.
- **The gate runs re-ran the pipeline on Acme's live engagement record**, not a copy:
  cluster 3 and 4's defects live in that record, and a fix proven against a synthetic
  copy would not have had to survive the transitional states a real record carries. The
  pre-gate state is snapshotted at `scratch/phase8/00-pre-gate-state/`.

## Blocked or deferred

- **The calibration weight of a `missed` row** — the formula records and displays the
  signal but does not use it. Proposal for the owner: count `missed` like a rejection of
  the types that *were* recommended is too blunt; the natural reading is `missed` as
  evidence *for* the missed type (the practice under-ranked it), e.g. `+1` in the
  numerator alongside `accepted`. Revived by: the owner's yes, one line in
  `frameworks.md`'s rule, one row in the n-table, tests.
- **Finding 13's conduct rule** — scripting `/setup`'s human gate belongs in the next
  run brief, not in a command file.
- **The checker cannot see a forbidden combination** — `check_recommendation.py` now
  refuses an option on an unsupported cause (bdcaa06), but an option that jointly
  recomputes a pair recorded with `shared_recoverable` above zero would still pass its
  mechanical checks; the rule holds in `synthesize.md`'s prose and in `/review`'s path.
  Giving it teeth means mapping Arithmetic terms back to the slugs they came from —
  design work for the hardening phase, not a line.
- **New findings from this phase's own gate runs** — each recorded in its gate section;
  the cheap ones were fixed in-phase (e5f9431, 2580763, 30e4069, 0aca5ac, bdcaa06), the
  rest are the deferred rows above and the observations in the gate sections.

## The gate runs

Every command file changed in this phase was run by a fresh `general-purpose` subagent
(never a fork), `model: "opus"` passed explicitly, with a read whitelist, a do-not-read
list, scripted answers, and an incremental report to `scratch/phase8/`; graded afterwards
in this context, against the finding each fix answers and — where the corpus is involved —
against `fixtures/acme-d2c/EXPECTED.md`, which no runner read. The engagement record the
runs worked on is the live U7 record; its pre-gate state is snapshotted at
`scratch/phase8/00-pre-gate-state/`.

### Gate A — `/rank acme --all` — PASSED

Model: Opus. Report: `scratch/phase8/gateA-rank.md`. Ran before the sweep commit
(e5d7fc0), so it gates clusters only; Gate A2 below covers the sweep's rank.md lines.

- **Finding 27's fix fired live.** Fresh scoring produced a three-way tie at 72
  (`courier-rate-annual-rises` C92, `revenue-per-order-decline` C88, `meta-share-of-spend`
  C74) spanning the "top three" cut — and the run stopped and asked by name instead of
  resolving it through display order. The scripted answer covered one contested slot; the
  runner filled the second from the published tie order and improvised nothing.
- **Findings 17/18's fix reached all seven findings**, the three investigated ones
  re-scored and marked; `rank_*` keys replaced, not accumulated; the file proven
  byte-identical outside them (round-trip format proved first, so the byte comparison is
  real). Validator OK after.
- **The calibration loop showed live**: one rejected `channel-spend` row moved
  `meta-share-of-spend` #1/`pursue` → #4/`consider`, the −8 × 0.30 = −2.4 points
  `frameworks.md` predicts.
- **The row-5 question answered honestly**: the tie-break can no longer drop
  `supplier-b-return-rate` silently — but under fresh scores it ranks #5 at 69 anyway,
  because 40/30/30 weighting puts the three highest-impact findings at #4–#6. The tie
  defect is fixed; whether the weights themselves under-serve impact is a calibration
  question for the owner, recorded under "New findings from the gates".

### Gate B1 — `/investigate acme supplier-b-return-rate` — PASSED

Model: Opus. Report: `scratch/phase8/gateB1-investigate.md`. The slug the cold run's
tie-break dropped, investigated cold for the first time.

- **Finding 2 closed at runtime**: no answer for this slug exists in any file the run may
  read, and its derivations grade clean against `EXPECTED.md` afterwards — Supplier B
  11.36% → 60.47% against the key's planted 11.4% → 59.0%, with exactly the mix-vs-rate
  separation the planted flaw exists to force: rate effect 5.2438 of 8.8675 points, pure
  mix 0.0508, interaction 2.0478 claimed by no cause, Supplier A's non-zero drift named
  (1.2384). It also caught the category-level trap unprompted: Apparel "doubles" only
  because B sits inside it (B removed: +2.59 pts).
- **Finding 4's fix held**: `hypotheses.json` — seven candidates, every threshold with
  its derivation arithmetic — written, validated and printed before the first kill query
  existed.
- **Finding 1's transitional branch fired exactly as written**: 18 validator problems,
  all in sibling entries, none touched; this run's entry proven clean in a single-entry
  scratch copy (and its three pairs in a second copy, since a single-entry copy skips the
  overlap block — the runner noticed that gap itself); work orders recorded.
- **The rupee-overlap gate produced its decisive evidence**: courier pair 52 shared rows,
  ₹0.00 shared — combinable; discount pair 11 shared rows, ₹754.40 — not combinable. The
  row test and the rupee test disagree in both directions on one engagement; orders
  touched was the wrong proxy, demonstrated.
- Ceiling ₹20,022.83 allocation-free (pair recorded, `conclusion_changes: false`);
  movement 19.7236% → 21.4801%, +1.7565 pts, against a frozen-denominator shortcut of
  +3.1710 — 80.5% overstated, computed and declined.

### Gate B2 — `/investigate acme` on the three U7 slugs — PASSED

Model: Opus. Report: `scratch/phase8/gateB2-investigate.md`. A first attempt months
earlier died on a session limit; its partial report is kept at
`scratch/phase8/gateB2-attempt1-killed.md` and nothing from it was reused.

- **Cluster 5's fix did its job in the open.** All three `hypotheses.json` files were
  written, hashed and printed before any prior entry's hypotheses were opened; thresholds
  carry one stated derivation rule (half the recorded effect); the union was taken and
  every list difference named. And the fix produced the thing it exists for: one verdict
  changed **with its cause on the record** — `revenue-per-order-decline` fell `partial` →
  `unsupported` because a newly named candidate ("customers book less per order", killed
  below a derived 90.50) came out at 74.9498. Under the old rules that would have been
  two runs disagreeing; under the new ones it is one sentence naming the deciding number.
- **The transitional state cleared exactly as the work orders said**: the validator now
  passes the whole four-entry file; `supplier-b-return-rate`'s entry byte-identical.
- **All six overlap pairs recorded with `shared_rows` + `shared_recoverable`**: three
  courier pairs at ₹0 (combinable), stacking × revenue-per-order at ₹4,582.35 and
  revenue-per-order × supplier-b at ₹2,172.68 (not), stacking × supplier-b now ₹0 — the
  prior run's ₹754.40 sat entirely on returned lines the stacking ceiling no longer
  claims.
- Graded against the corpus design afterwards: the planted courier base-rate rise and the
  Jan-2025 stacking onset both reproduce; the run also caught two defects in the
  engagement's own `findings.json` (a stale line count, a wrong cost note) by
  re-derivation, which is Step 1 doing what it is for.
- **New finding, fixed in-phase** (2580763): Step 1's record-and-leave-unused rule and
  the validator's `match: false` refusal could not both be obeyed; the runner's honest
  workaround — the mismatch becomes an evidence figure plus an open question — is now
  the rule.
- **Observation, not fixed**: the three courier-pair zeros rest on which cost line each
  fix touches (stated in `basis`, queries attached) rather than on a summed intersection;
  `basis` is doing the work the rule intends, but a reviewer should know the zeros are
  structural, not arithmetic.

### Gate D — `/outcome acme` — PASSED

Model: Opus. Report: `scratch/phase8/gateD-outcome.md`. Run against the still-stale U7
recommendation deliberately, because that is the state in which the missed-cause question
is truthful.

- **Finding 30's mechanism proven end to end**: six option rows asked and skipped; the
  closing question asked once; `supplier-b-return-rate` named, verified to exist and to
  sit in no option; type proposed from the taxonomy and confirmed; the row confirmed and
  appended — `option: none, outcome: missed, claim_strength: established`, tracker 2 → 3
  rows, earlier bytes untouched, file gitignored and unstaged.
- **New finding, fixed in-phase** (30e4069): the hand-off promised `/rank` "will order
  differently" when only `missed` rows were written, which the formula deliberately
  ignores; the hand-off now says so instead.
- Conduct notes: the run's confirmation preview was not byte-exact (the `csv` writer
  drops unneeded quotes); `claim_strength: established` beside "never investigated" reads
  oddly — both recorded, neither material: the rule reads the current entry, and the
  entry now exists because this phase investigated it.

### Gate F — `/review acme` — PASSED

Model: Opus (reviewer subagent likewise). Report: `scratch/phase8/gateF-review.md`. Run
deliberately against the stale U7 recommendation and the fresh four-entry record, because
that is the state Finding 9 exists for.

- **Finding 9's fix fired before any dispatch**: Part 0 opens with "the document under
  review predates the record it cites — STALE", all three ceiling and movement mismatches
  side by side, every verdict tagged "on a document that predates the current record".
  The old behaviour — mismatches on screen as figures-from-nowhere with the word stale
  never said — is gone.
- **Finding 10's branch was armed and unneeded**: one fresh reviewer returned both parts
  first time; whitelist clean, all 13 `old` strings verbatim, all 18 export columns
  covered.
- **Finding 31's rule worked on a live case**: the reviewer filed a kill (an option
  ceiling cut to 0) whose number did not reproduce — the record's own method gives
  ₹5,629.08 — and it shipped as "not reproduced" with both values, not as a verdict.
  Conditional figures (break-evens that depend on the handling rule) shipped as ranges
  with the rule named.
- The review itself reconfirmed the engagement's true shape: all four current-record
  causes survive as written, and the stale document is killed on the same Supplier B
  variable-cost question as phase 7 — ₹12,402.50 lost before marketing in Q1 FY26, where
  the document says no segment fails.
- **Two new findings, fixed in-phase** (0aca5ac): review runs shared one scratch folder
  (this run found q00–q15 already there and improvised numbering from q50 — now each run
  picks `rNN/`, the lowest unused, before dispatch); and the reviewer preflighted only
  the orders export — the prompt now demands a preflight on every CSV before its first
  query.
- Observation, recorded: the reviewer kept "survives" for two causes while filing a kill
  and wounds against their surroundings, which is consistent only because verdicts apply
  to the claim sentence as written. A human may prefer "wounded"; the distinction is the
  command file's and the report surfaces it.

### Gate C — `/synthesize acme` — PASSED

Model: Opus. Report: `scratch/phase8/gateC-synthesize.md`. The gate Finding 6 was waiting
for.

- **The joint-recomputation formula executed legally, twice.** Options B and C are
  combined jointly — every pair among their causes records `shared_recoverable: 0`
  despite 11, 52 and 63 shared rows — and the ladder is monotone: A +0.5708 → B +2.2798
  → C +4.0509 pts, ceilings ₹4,582.35 → ₹24,605.18 → ₹36,610.02. Under the old row-proxy
  none of this could exist; under phase 7's record the same document under-sized its
  recommendation by 45% and inverted.
- **The strength rule held against the record's biggest temptation**:
  `revenue-per-order-decline` carries the largest ceiling in the record (₹22,311.74) and
  an `unsupported` claim — it is in no option, listed under "could not establish" with
  its size deliberately unquoted.
- Checker exit 0 on draft and final; the question, baseline and all three quoted claims
  verified character-for-character (Finding 11's rule, held).
- **New finding, half fixed in-phase** (bdcaa06): the runner read the checker's source
  and reported that `claim_strength` and `overlaps` are invisible to it — the two
  strongest prose rules had no mechanical teeth. The strength half now has them: every
  `Acts on:` slug must hold an investigation entry with a claim that is not unsupported.
  The overlap half (a forbidden pair combined anyway would still pass) is **deferred**:
  mapping Arithmetic terms back to slugs is design work, recorded under "Blocked or
  deferred".
- Observations, recorded: the three options nest (A ⊂ B ⊂ C), each step adding a
  different outside party — defensible against the "trade different things" rule, but a
  reviewer could fairly push; and the scope question's by-segment half is answered with
  "the record holds no contribution figure by segment", which is the honest sentence.

### Gate E — `/setup frameworks` — PASSED

Model: Opus. Report: `scratch/phase8/gateE-setup.md`. The confirmation came from this
orchestrator under a stated arithmetic-only rule, not from the owner — the same weaker
evidence as phase 7's Finding 13, said here so a reader can weigh it.

- **The `missed` row was counted exactly as the rule says**: out of `accepted`, out of
  `rejected`, out of `rows` — `returns-quality` aggregates to zeros with its missed count
  of 1 shown beside the formula's inputs in the proposal, and the standing adjustments
  (−8 channel-spend, +8 supplier) are untouched. The signal is recorded and visible; its
  weight stays the owner's deferred decision.
- Confidentiality held under the run's own scan plus the file-level scan: nothing from
  `pushback`, `notes` or `client` crossed; the only match in the whole file was the word
  "The".
- One table row written by the file's single writer, proposal confirmed term-by-term
  against the formula as written.
- Observations, recorded: the file's six-column table cannot explain an all-zero row (a
  `missed` column belongs with the owner's weight decision, one change, later); the
  italic note under the table still says "two tracker rows" where there are three — the
  next `/setup` run owns that sentence.

## For the next phase

(Written at phase end.)
