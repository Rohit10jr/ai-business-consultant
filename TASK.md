# TASK — start here

**ai-business-consultant** is a Claude Code harness that runs a consulting engagement end
to end — and, since phase 11, ends it with a document a human can send. Phases 0–11 are
on `main` (or in PR #20): nine commands, 256 tests, two corpora, two engagements, one
complete arc. Phase 12 builds the last planned piece: the practice's mirror.

> **Status: phase 12 is COMPLETE on this branch** — read `PROGRESS_PHASE_12.md`. With
> it, the planned roadmap (phases 0–12) is done: ten commands, 282 tests, the loop
> closed for machine and human both. What remains is use, not construction: more
> engagements (a second meridian engagement on the card programme is the named
> candidate), and the first-real-client privacy checklist before any non-fixture corpus
> lands. The brief below is kept as built.

---

## Your assignment

**Build `/practice` — the view over what the practice has learned.** The machine half of
the learning loop already runs (`/outcome` → `tracker.csv` → `/setup` → calibration →
`/rank`); nothing yet shows it to the human. The owner decided the shape:

1. **The aggregation is a Python tool, `tools/practice_view.py`** — stdlib csv, reads
   `practice/tracker.csv` and `practice/frameworks.md`, writes `practice/view.md`,
   deterministic: same rows, same view, byte for byte. Mechanical counting is code, not
   prompt — the same reasoning that made the validators code.
2. **`/practice` is the thin command over it**: run the tool, present the view, explain
   nothing the view does not say. It takes no argument. **It is `/setup`'s inverse**:
   `/setup` writes `domains.md`/`frameworks.md` and never `view.md`; `/practice` writes
   `view.md` and nothing else — stated in both files so neither drifts.
3. **The thin case is the common case, not the edge case.** Every cloning user starts at
   zero rows. A finding type with fewer than 3 surviving rows gets "too few rows to mean
   anything yet", never a percentage; a tracker under 10 rows carries a standing header
   saying the whole view is early. This mirrors the calibration formula's shrinkage —
   the same honesty, now visible.
4. **Supersessions resolve first** — the `supersedes <recorded_on> <finding_slug>` rule
   `/setup` and `/handover` already apply. A corrected row never counts twice.
5. **`practice/view.md` is gitignored** — it derives from client-named rows and may name
   them; it is the user's local file, like the tracker itself.
6. **What the view shows**: rows/engagements/sectors counted; per finding type —
   proposed, accepted, modified, rejected, missed (with rule 3's honesty); the live
   calibration adjustments beside the rows that earned them; every `missed` row in one
   place (the practice's most expensive error class); per sector, same honesty; one
   footer naming what the view is not (a benchmark).

### The standard, unchanged

The tool carries unit tests built from synthetic rows — rich (patterns visible),
thin (honesty rules fire), superseded, absent file — no fixtures ceremony needed: test
data is constructed in the tests. The command carries a fresh-context gate run on the
real five-row tracker (the thin case, live), `model: "opus"`, graded after. Tier-1
review before the PR (`codex exec -m gpt-6.2-sol`). Micro commits; the owner merges.

## The rules that have not changed

1. **Client data never enters git** — `view.md` joins the gitignore beside the tracker.
2. **No number without a source** — every figure in the view is a count over named
   tracker rows or a value quoted from `frameworks.md`; the tool cites nothing else.
3. **Keep shell commands short**; commit with `git commit -F .git/COMMIT_MSG`; never
   write file contents through the shell.
4. **Work on `phase-12-practice-view`, never `main`.**
5. **The harness never contacts anyone.**
6. `CLAUDE.md` wins over this file where they differ.

## When you are done

1. `PROGRESS_PHASE_12.md` — verdict first, the gate graded, review dispositioned.
2. `RUN_REPORT.md` — append the phase.
3. Tests green, tier-1 review run and dispositioned, branch pushed, PR opened.

Open with one paragraph: **can a user see what their practice has learned, and is the
view honest when the answer is "almost nothing yet"?** Answer it with the gate run.
