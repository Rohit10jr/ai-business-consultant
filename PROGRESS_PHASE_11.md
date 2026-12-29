# Phase 11 — IN PROGRESS   [branch: phase-11-handover]

(Verdict written when the end-state gate run answers it: can an engagement that recorded
an acceptance hand its client a document?)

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
