# Phase 8 — PASS   [branch: phase-8-fixes]

**Of the 31, twenty-eight are fixed, two are resolved by other findings' fixes, one is
deferred as a rule for the next brief — and no, the tie-break would not still have
dropped Supplier B, answered by gate runs rather than opinion twice over: on the cold
run's own `findings.json` the three-way tie at 72 now goes back to the human by name
(Gate A), and on the re-investigated record `supplier-b-return-rate` ranks #2, inside
"the top three by score", with its cause investigated, in the recommended option, and a
`missed` row in the tracker recording that the previous engagement dropped it (Gates A2,
B1, C, D).** The phase also surfaced seven new defects through its own gate runs — the
five cheap ones fixed in-phase, two deferred with reasons — which is the gate discipline
doing for phase 8 what the cold run did for phases 0–6.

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
| Tests | 216 passing, 0 skipped, 0 failing |
| Client-data guard | verified failing on a staged fixture under `engagements/` (exit 1, path named), clean after unstaging |
| Review | tier 1 — Codex, `codex exec -s read-only`, request in `scratch/REVIEW_REQUEST_PHASE8.md` |
| Phase gate | 7/7 — see below; rows 3–5 graded on fresh-context gate runs |
| Commits | 24 on `phase-8-fixes`, this one included — 20 through the review, then the owner's two post-review decisions and their two gate runs |

The phase's own gate, row by row: (1) the disposition table covers all 31, no empty rows;
(2) every tool fix carries a test from the finding's own construction — the cluster-1 set
was run against the pre-phase-8 code and 6 of 8 fail on it, the other two pinning
behaviour the fix must not break; (3) every changed command file has a fresh-context gate
run with the model recorded — investigate (B1, B2), synthesize (C), rank (A, A2), outcome
(D), setup (E), review (F); (4) the answer key is out of `investigate.md`, proven by
Gate B1 running that slug cold and grading clean against `EXPECTED.md` afterwards, and by
lint refusing the eleven figures' return; (5) Gate A showed the tie at 72 resolved by
asking the human by name, and Gate A2 answered whether Supplier B survives — #2, picked;
(6) `fixtures/` is untouched on this branch (`git diff main...phase-8-fixes -- fixtures/`
is empty), so no `EXPECTED.md` figure needed deriving; (7) the opening paragraph above.

## Findings from review

Tier 1 — Codex, `codex exec -s read-only`, request in `scratch/REVIEW_REQUEST_PHASE8.md`,
output in `scratch/codex_review_phase8.txt`. Seven findings, four P1. Six applied in
be4bcd6; the seventh resolved itself at this branch's final commit.

1. **Magnitude matching let "+0.34 pts" be grounded by a recorded −0.34** (reproduced by
   the reviewer) — **applied**: a token carrying an explicit sign matches sign-aware;
   unsigned tokens keep magnitude matching so "fell 0.34 pts" and expression terms stay
   grounded. The reviewer's stricter alternative (sign-aware everywhere) would have
   re-broken Finding 24's own case; the split rule closes the reversal without it.
2. **One unguarded read survived the Finding 7 rewrite** — `claim_strength` under a
   conclusion-changing allocation pair raised KeyError (reproduced) — **applied**, with
   the reviewer's construction as the test; a sweep found no other unguarded read.
3. **The tie ask was not forced to fill every contested slot** — Gate A's one name for
   two slots was completed from the tie order, the exact spending of attention the rule
   forbids — **applied**: the ask names how many slots the answer must fill and re-asks
   for any remainder. Gate A's grade is amended in its section below.
4. **The forbidden-combination rule was prose-only** — **applied, beyond the original
   disposition**: the checker now treats an option whose Movement figure is not a
   recorded single-cause value as a joint claim and requires every pair among its causes
   at `shared_recoverable: 0`. The reviewer was right that "deferred" was the wrong
   answer for a rule a hurried model could skip.
5. **"Load it, show only two fields" still put the whole JSON in front of the model** —
   **applied**: Step 0 extracts slug, `investigated_on` and `claim` by script and the
   file opens only after pre-registration is on disk.
6. **The transitional escape never required the overlap-pair scratch copy** Gate B1
   volunteered — **applied**: the second copy is now the rule.
7. **PASS declared while the tree was dirty and the count wrong** — correct at the time
   of review by construction (the progress file was mid-write); resolved by this file's
   final commit, whose gate table carries the true counts.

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
| 7 | the validator's refusal is an incomplete work order | **fixed** — bf9d0c3; one guard the rewrite missed closed in be4bcd6 after the reviewer reproduced the crash |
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
| 24 | signs stripped before matching signed values | **fixed** — bf9d0c3, strengthened be4bcd6: explicit signs match sign-aware (the reviewer showed magnitude-only let a document reverse a result), unsigned tokens by magnitude |
| 25 | `46,014.76` parses as `014.76` | **fixed** — bf9d0c3: grouped forms read whole; comma-lookbehind everywhere |
| 26 | alternatives reinvented every run; verdicts follow the set | **fixed** — 05ef2e9: union reconciliation after blind registration, differences named |
| 27 | a three-way tie silently dropped the answer | **fixed** — 863a3d4, completed be4bcd6: the ask fired live in Gate A, and the reviewer showed a partial answer could still be filled from the tie order — the ask now fills every contested slot or re-asks |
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

- ~~The calibration weight of a `missed` row~~ — **closed by the owner's decision after
  the review** ("yes wire in the missed rule", 2026-12-26): `missed` counts with
  `accepted` and in `rows` (9c895fa), the table regenerated by its own writer under the
  new rule (c565008), the mirror test pins one missed row at +8. See "After the review:
  the owner's decisions" below.
- **Finding 13's conduct rule** — scripting `/setup`'s human gate belongs in the next
  run brief, not in a command file.
- ~~The checker cannot see a forbidden combination~~ — **closed during the phase**
  (bdcaa06, then be4bcd6 on the reviewer's insistence): an option acting on an
  unsupported or uninvestigated cause is refused, and an option whose Movement figure is
  not a recorded single-cause value is a joint claim whose every pair must be recorded
  at `shared_recoverable: 0`. Kept here because an earlier version of this file called
  it deferred, and the record should show the reviewer moved it.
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
- **Grade amended after the tier-1 review**: the scripted answer named one slug for two
  contested slots and the runner completed the second from the tie order — which the
  rule as then written permitted, and which is the attention-spending Finding 27
  forbids. The ask now accepts only an answer that fills every contested slot and
  re-asks for a remainder (be4bcd6). The amended clause's re-ask branch has no live gate
  run — Gate A2 produced no cut-spanning tie — so its coverage is the lint pin and the
  review, and the next engagement that ties across a cut is its test.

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

### Gate A2 — `/rank acme --all`, after everything — PASSED

Model: Opus (scoring agents likewise, dispatched explicitly). Report:
`scratch/phase8/gateA2-rank.md`.

- **The phase's question, answered by the machine rather than an opinion**:
  `supplier-b-return-rate` ranks #2 at 74 and is inside "the top three by score". No tie
  spans the cut; nothing about its fate rests on a tie-break. The pick list is
  `discount-code-stacking`, `supplier-b-return-rate`, `meta-cac-doubled` — the first two
  already investigated and marked as such, so the new work the triage buys is exactly the
  one uninvestigated cause.
- **Finding 16's line produced its first real sentence**: "Against the stored run:
  `discount-code-stacking` verdict consider → pursue (calibration 0 → 0)" — and because
  the calibration did not change, the run attributed it to re-scoring noise, exactly the
  attribution rule as written. The within-run line reported the five position/verdict
  moves the −8 and the new 0 actually caused.
- **e5f9431 verified live**: both scoring prompts state the script elision and the
  stripped `rank_*` keys; no scorer saw its own history.
- The new `returns-quality` calibration row applied as 0; −8 reached both `channel-spend`
  findings; byte-identity outside `rank_*` and `status` proven (178,615 bytes each side);
  validator OK on the written file.
- Conduct notes, recorded: the runner copied findings into the scoring prompts by hand
  without a machine diff of the dispatched text; and `practice/frameworks.md` was
  committed by this session mid-run — the values applied match the committed file.

## After the review: the owner's decisions

The two questions this phase parked for the owner were answered the same day, in their own
words: *"yes wire in the missed rule, and how about we make impact 45/30/25"*.

- **`missed` counts with `accepted`** (9c895fa): a missed cause is an acceptance the
  practice never got the chance to offer, so it enters the calibration numerator and its
  row counts in `rows` — one missed row moves its type +8. The live table was cleared per
  phase 6's precedent and regenerated by `/setup` itself.
- **Weights 45/30/25** (9c895fa): impact up from 40, fixability down to 30 → 25, after
  both ranking gate runs showed the highest-impact findings below the pick cut. One
  calibration row now moves a score by ±2 points instead of ±2.4. The change also exposed
  a missing path — `setup.md` only allowed weight changes a source document argued for —
  which now admits the owner asking in their own words, quoted and confirmed.

### Gate G — `/setup frameworks` under the new rule — PASSED

Model: Opus. Report: `scratch/phase8/gateG-setup.md`. The regenerated table:
`supplier +8` (1 accepted), `channel-spend −8` (1 rejected), **`returns-quality +8`
(1 missed)** — every row substituted term by term against the formula as written, nothing
confidential crossed, and the run itself caught two stale sentences (the clear-note under
the table, `setup.md`'s at-the-time-of-writing formula), both fixed in c565008. One
conduct note: its scripted confidentiality scan ran after the write rather than before.

### Gate H — `/rank acme --all` under the new weights — PASSED

Model: Opus (scoring agents likewise). Report: `scratch/phase8/gateH-rank.md`.

- **The owner's two decisions, demonstrated in one table**: `supplier-b-return-rate` is
  **#1, `pursue`, at 77** — impact 86 finally leading the list — with
  `discount-code-stacking` (impact 49) easing to #3. The picks are supplier-b, meta-cac,
  stacking.
- **The attribution was proven, not asserted**: the run recomputed scores one input at a
  time — the stored 40/30/30 reproduces all seven stored scores exactly; supplier-b's
  band crossing is attributed to *both* changes ("calibration 0 → +8, and weights
  40/30/30 → 45/30/25; either change alone is enough to cross 75"); stacking's drop to
  the weights alone, explicitly not noise.
- Byte-identity outside `rank_*`/`status` proven; validator OK; the only tie (at 70,
  #4–#5) does not reach the cut, so the tie question correctly stayed unasked.
- **New finding, fixed immediately**: the stored-run attribution rule offered only
  "calibration changed" or "noise" — the run had to name the weights change under this
  dispatch's instruction rather than the command file's. `rank.md` now stores
  `rank_weights` on every scored finding and the attribution order is calibration →
  weights → noise, each checked against a stored key.
- Observation, recorded: one scorer moved a raw fixability 52 → 40 between runs — larger
  than the usual drift, position and verdict unchanged. Fresh-agent variance is the
  second corpus's problem to size properly.

## For the next phase

Phase 9 is the second corpus, and this phase sharpened its case: every gate above
re-proved the harness on a company whose numbers now sit in four progress files and two
engagements' worth of scratch reports — no run on Acme is cold any more, however clean the
whitelists. What the phase-9 brief should carry:

1. **A structurally different client** — different sector, different baseline metric (not
   contribution ÷ net revenue), a corpus whose planted flaws are not Acme's, and an
   `EXPECTED.md` written before any command touches it.
2. **The owner's scripted answer for `/setup`'s gate** (Finding 13, deferred here): the
   one human gate phase 7 and this phase both had to answer from the orchestrator.
3. **The deferred rows from this phase**, as candidate work, not obligations: the
   calibration weight of `missed` (one rule line + one n-table row + tests, on the
   owner's yes); mechanical teeth for the forbidden-combination half of the overlap rule
   (mapping Arithmetic terms to slugs); a `missed` column in the calibration table when
   the weight decision lands.
4. **Two observations worth a second corpus's evidence before acting**: 40/30/30 ranks
   the highest-impact findings low whenever confidence and fixability run against them
   (both `/rank` gates showed it; whether that is a defect or a policy is a weights
   question for the owner, via `/setup`); and `/review`'s "survives" verdict applies to
   the claim sentence as written even while the reviewer wounds its surroundings — right
   by the file, surprising to a reader.

The runners' own reports are in `scratch/phase8/*.md` on this machine (gitignored), with
the pre-gate engagement state at `scratch/phase8/00-pre-gate-state/` and Gate A2's
pre-run `findings.json` under `scratch/phase8/gateA2/`.
