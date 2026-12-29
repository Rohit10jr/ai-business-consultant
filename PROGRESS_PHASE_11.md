# Phase 11 — PASS   [branch: phase-11-handover]

**Can an engagement that recorded an acceptance hand its client a document? Yes —
answered twice over.** H1 recorded the real acceptance (`/outcome meridian`: Option B
accepted, the new `measurement` type reaching the tracker, every nits-sweep rule firing
live). H2 then rendered it cold: `handover.md` checker-clean, `handover.html` always,
and `handover_meridian.pdf` compiled and **visually inspected** — the inspection loop
caught margin overruns, split figures and a wrong quote mark that every exit code
missed, exactly as the reference pattern promised. H2b regenerated the set under the
fixed command: checker clean on the first draft, no internal path anywhere, a send-ready
document in the engagement folder. The adversarial proof held — one altered digit and
the checker refused. Three gate runs, two harvests (five gaps each) and a tier-1 review
("Hold" — three P1s: superseded acceptances, decision-contradicting plans, trimmable
checker grip) all folded into the command the same day. The pipeline now ends where a
consulting engagement actually ends: with something you hand the client.

## Gate

| Check | Result |
|---|---|
| Tests | 256 passing, 0 skipped, 0 failing |
| End-state gate | H2/H2b: all three artifacts, checker exit 0, PDF visually inspected, adversarial figure refused |
| Review | tier 1 — Codex (`gpt-6.2-sol`); 3 P1 + 5 P2, all applied; one honest coverage note below |
| Guard | handover outputs land under gitignored `engagements/`; tracked additions are the command, two templates, tests, docs |
| Commits | micro, per the owner's instruction — each one small enough to read in a minute |

## What shipped

- **`.claude/commands/handover.md`** — the ninth command. Render-never-rewrite: the
  handover is selected and laid out from `recommendation.md`, `investigation.json` and
  the tracker's accepted/modified rows; no figure is computed, rounded or first-stated
  in it, and `tools/check_recommendation.py` must exit 0 on the draft before any
  rendering happens. Preconditions make the tracker the witness: no accepted or
  modified row, no handover — the stop message sends the human to `/outcome`.
- **The degradation ladder, owner-fixed before the build**: `handover.md` (canonical,
  checker-gated) → `handover.html` always (print-first CSS, works on every clone, a
  browser prints it to PDF) → a typeset PDF only where `lualatex` is on PATH, with the
  reference pattern's mandatory compile-and-visually-inspect loop
  (`docs/REFERENCE_PATTERN.md` §5) and LaTeX-special escaping called out (client data
  is full of `$` and `%`). A missing toolchain is one report line, never a blocking
  question, never a failed run.
- **`templates/handover.html` and `templates/handover.tex`** — tracked product, read
  never written by runs. The TeX template's plainness is a tested contract: geometry
  and parskip only, because the reference repo's recorded pitfalls were all
  font/package exotica. Compile-probed on this machine before any gate: the probe body
  (with `$`, `%`, `&`, `_` escapes and a table) compiled exit 0 and passed visual
  inspection (`scratch/phase11/texprobe/`).
- **Six pins** in `tests/test_command_files.py` (`HandoverTests`, `TemplateTests`):
  no-outcome-no-handover, render-never-rewrite with the checker gate, the degradation
  ladder, never-sends, the templates' exact marker counts, and the `\usepackage`
  whitelist that keeps the TeX template plain. Suite at 255.

## The gate runs

### H1 — `/outcome meridian`, the real one — PASSED, and it earned a fix

Model: Opus. Report: `scratch/phase11/H1-outcome.md`. The client (the owner, in role)
accepted the recommended Option B; nothing else was decided.

- **Every nits-sweep `/outcome` rule verified live**: the Step 1 table led with the
  recommended option's rows; the once-per-run fields arrived at the first row's preview
  (never earlier); the copy-forward shortcut fired on both repeated slugs and showed
  every answer it would carry, the question-4 slot included.
- **The taxonomy addition verified live**: the broken-KPI cause typed `measurement`,
  confirmed, written — the word that did not exist two days ago is now in the tracker.
- **Two rows appended** (`B`/`kpi-zero…`/`measurement`/`accepted`,
  `B`/`transformer-like-for-like…`/`unit-cost`/`accepted`), existing rows untouched. The
  handover's precondition now exists in the tracker.
- **The run surfaced a real defect, found by a script conflict**: the shortcut was
  offered *before* the outcome question and never mentioned skip — a reflexive "yes" on
  an undecided option would have recorded an acceptance the client never gave. The
  runner judged correctly (skip won; the tracker feeds calibration and is append-only).
  Fixed in the same hour (f26c52f): question 1 is always asked first, and the shortcut
  carries only the remaining answers, only when the outcomes match. The shortcut's copy
  path is therefore still untested live — recorded honestly; its logic is now simpler
  than the version H1 declined.
- Runner self-report: it overwrote a scratchpad helper file outside the repo without
  looking first — no repo impact, noted for brief hygiene.

### H2 — `/handover meridian`, the end-state gate — PASSED, with a harvest

Model: Opus. Report: `scratch/phase11/H2-handover.md`.

- **All three artifacts exist**: `handover.md` (checker verdict verbatim: "OK - every
  figure … traces"), `handover.html`, `handover_meridian.pdf` with its `.tex` kept.
  Option B rendered from the two H1 tracker rows; A and C listed as "no decision
  recorded"; the mix finding and stakeholder section trimmed with reasons.
- **The compile-and-look loop earned its keep on its first outing**: pass 1 caught a
  Movement line running 12pt into the margin, figures split across lines, a wrong
  opening quote and bad table spacing — all invisible to exit codes; pass 2 clean (a
  0.2pt overfull remains, invisible). Two iterations, all seven pages viewed each time.
  The template needed no edits.
- **The adversarial proof held**: one digit changed in a copy ($735,121.51 →
  $753,121.51) and the checker exited 1 naming the figure. The real handover stayed
  clean.
- **The harvest — five command gaps, fixed in the same hour (d79ac2d)**: Step 1's
  section list lacked the `## Arithmetic` section the checker reads by name (the run
  had to add it to pass Step 2 — the conflict is now resolved in the file); no mapping
  rule for `###` though the checker's overlap rules key on option headings; unanswered
  scope parts had no home (now "Not established: …" under What-would-change);
  the source table leaked internal `scratch/` paths to the client (now: keep the label,
  drop the path); the mandated closing line overclaimed queries for arithmetic-derived
  figures (now says "or to arithmetic shown in this document").
- Honest residue: the run viewed only 2 of the HTML's 7 printed pages — the command
  mandates visual inspection for the PDF only; the HTML's print behaviour is the
  template's tested contract, not the run's. Recorded as the known trade.

### H2b — `/handover meridian` regenerated under the fixed command — PASSED

Model: Opus. Report: `scratch/phase11/H2b-handover.md`. Run in parallel with the tier-1
review, against the command as fixed after H2 (d79ac2d) — so the engagement folder ends
the phase with a send-ready document, not one that leaks `scratch/` paths.

- **All five H2 fixes worked as written**: checker exit 0 on the first draft (H2 needed
  an improvised section; H2b needed none), the Arithmetic section in place by rule, no
  internal path anywhere in `.md`/`.html`/`.tex`/source table, the closing line exact.
- **The inspection loop caught five layout defects across 3 iterations** (margin
  overrun, a split from→to pair, a wrong quote mark, a stranded table fragment, a
  lonely page) — and its own fix dropped a space that iteration 3 caught. The loop is
  doing exactly what the reference pattern promised.
- **Its own harvest — five judgement calls the file did not cover** — folded into the
  command in the same hour (e6e7ba1, with the review fixes): per-option typed lines
  quoted as they stand; dangling cross-option references quote the referenced text;
  out-of-section qualifiers ride along; "query name" defined; the practice's own
  register trimmed, never rephrased. It also split a 42-row table across pages by
  hand — the rule the review asked for and the fix now states.
- Runner self-report: two scratchpad helper files outside the repo overwritten without
  looking first — second occurrence this phase; the brief template now needs a line
  ("create new helper files; never overwrite an existing scratchpad file"), recorded
  for the next phase's briefs.

## Findings from review

Tier 1 — Codex on `gpt-6.2-sol` (the pinned model was deprecated mid-sweep; the
successor from the config's own migration table). Request:
`scratch/REVIEW_REQUEST_PHASE11.md`; output: `scratch/codex_review_phase11.txt`.
Verdict as delivered: **"Hold Phase 11"** — three P1s, five P2s, all real, all applied
(e6e7ba1) except where noted:

1. **P1 — a corrected rejection could still open the gate**: the precondition read the
   tracker flat, ignoring `supersedes` rows, and matched on option letter alone.
   Now: supersessions resolve first, and a surviving row must match the current
   recommendation by letter *and* slug.
2. **P1 — the action plan could contradict the recorded decision** (sequencing from an
   option the client never accepted; both causes rendered when only one row was
   confirmed; a modification quoted but not obeyed). Now: acceptance is per
   option/slug row, "What to do first" renders only decision-supported steps, the
   modification governs.
3. **P1 — the checker's structural grip could be trimmed away** ("kept whole" vs "trim
   freely"; no `- Acts on:` named). Now: the entire option block verbatim, typed lines
   never trimmed/demoted; set-aside figures from that option's own lines only.
4. **P2 — prose fidelity had a rule but no gate** → quote-never-paraphrase, connective
   sentences bounded, a pre-gate re-read against sources.
5. **P2 — the PDF path handled an absent executable only** → both loops bounded at
   three rounds, HTML the deliverable after; the template-edit exception deleted — a
   run never edits a template.
6. **P2 — conversion under-specified** → escape-first one-pass substitution, `~ ^ \`
   mappings, glyph policy, nested lists and inline code defined.
7. **P2 — long tables** → HTML breaks between rows with the header repeating (template
   CSS changed, pinned); TeX tables split with "(continued)".
8. **P2 — pins bind phrases**: acknowledged as the lint's standing limitation (its own
   docstring says so); the load-bearing phrases are now pinned, and the behavioural
   evidence is the gate runs, not the pins.

The reviewer's "examined and sound" list covered the same-client filter, the stop
states, the checker-before-render order, the Arithmetic-whole rule, the no-send rule
and the gitignore boundary. **Honest gate-coverage note**: H2b ran against the command
as of d79ac2d — the review fixes in e6e7ba1 are lint-pinned but have no fresh gate run
of their own; the next engagement's `/handover` is that run.
