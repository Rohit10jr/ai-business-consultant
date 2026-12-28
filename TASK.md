# TASK — start here

**ai-business-consultant** is a Claude Code harness that runs a consulting engagement end
to end. It is built, it survived its cold run and the fixes (phases 0–8), and it has now
met its first real corpus (phase 9): 57,804 real purchase-order lines, a found-not-planted
answer key, six of seven commands performing on first contact — and one precise,
structural failure. Phase 10 is the mechanic's turn again.

---

## Already on `main` — do not rebuild, do not re-run

Eight commands, 224 tests, the client-data guard (now with its first live catch), two
corpora — `fixtures/acme-d2c` (synthetic) and `fixtures/austin-po` (real, public,
provenance-pinned) — and the phase-9 record.

## Your assignment

**Fix what the real corpus found. The brief is `PROGRESS_PHASE_9.md` §"For the next
phase"** — six clusters, in order. Read the whole progress file first: every cluster's
findings carry their evidence in the R1–R7 sections, and the runners' own reports are in
`scratch/phase9/` on this machine.

The order matters and the record says why:

1. **The percentage-shaped core** — the movement schema, the joint formula and the
   checker all assume a ratio-in-points baseline; a dollars-per-unit KPI made every legal
   draft checker-illegal. Currency belongs here too: the template demands ₹ while the
   client's data is $ — units *and* currency derive from the baseline, never the
   template. This blocks every non-ratio client and gates everything else.
2. **Ceiling semantics** — "large metric effect, no cash" ($0), unsized causes in
   options, and a literal Step-6 reading that can exceed what was overpaid.
3. **Triage on non-points baselines** — impact bands, signed impacts, scope areas capped
   below the cut.
4. **The checker's two blind spots** — quoted currency-prefixed negatives; integer dollar
   figures in prose.
5. **Loop-closure completeness** — `/outcome`'s refusal must name its case, and a missed
   cause must be recordable without a recommendation.
6. **The cheap sweep** — preflight's date-format gap, review's verbatim-paste rule at
   140k characters, pre-registration preload, and the orchestration lessons for briefs.

### The standard, unchanged from phase 8

A tool fix carries a test that fails on the old code, built from the finding's own
construction. A command-file fix carries a fresh-context gate run — blank
`general-purpose` subagent, never a fork, `model: "opus"`, whitelist and scripted answers
in the prompt, graded afterwards. The licence runs exactly as far as a recorded finding.
And the decisive end-state gate: **a `/synthesize meridian` gate run must legally write
`engagements/meridian/recommendation.md`** — the document phase 9 could not produce — with
the checker clean on a dollars-per-unit baseline, and `/outcome` able to reach its
missed-cause question against it.

## Read in this order

| # | File | Why |
|---|---|---|
| 1 | `CLAUDE.md` | The rules, including which model a subagent runs on |
| 2 | **`PROGRESS_PHASE_9.md`** | **The assignment**: the verdict, R1–R7, the six clusters |
| 3 | `RUNBOOK.md` | The build loop, gates, fail-stop rules |
| 4 | `fixtures/austin-po/README.md` | The real corpus's provenance and rules |
| 5 | `AGENTS.md` | What a reviewer judges this on |

You will read `fixtures/*/EXPECTED.md` (both corpora) — updating acme's is in scope if a
schema change moves its figures; austin-po's key changes only if your own queries prove a
figure wrong, with the query shown. That read disqualifies your context from running
pipeline commands: every gate run goes out fresh, graded after.

## The rules that have not changed

1. **Client data never enters git** — and the corpora's allowlist decisions live in
   `tools/check_no_client_data.py`, one explicit entry each, never a glob.
2. **No number without a source** (`BUILD_PLAN.md` §3) — including every figure a schema
   migration touches in either `EXPECTED.md`.
3. **Keep shell commands short**; commit with `git commit -F .git/COMMIT_MSG`; never
   write file contents through the shell.
4. **Work on `phase-10-fixes`, never `main`.** One commit per meaningful change. The
   owner merges.
5. `CLAUDE.md` wins over this file where they differ.

## When you are done

1. `PROGRESS_PHASE_10.md` — RUNBOOK format, plus a disposition table covering every
   finding the six clusters name. No empty rows.
2. `RUN_REPORT.md` — append the phase; the meridian engagement section gets its "after"
   only if the end-state gate run produced the recommendation.
3. Tests green, guard re-proved, tier-1 review run and dispositioned.
4. Branch pushed; no merge to `main`.

Open with one paragraph: **can a dollars-per-unit client now get a recommendation?**
Answer it with the end-state gate run, not an opinion.
