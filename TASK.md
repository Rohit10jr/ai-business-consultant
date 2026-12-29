# TASK — start here

**ai-business-consultant** is a Claude Code harness that runs a consulting engagement end
to end. It is built, cold-run, fixed, proven on a real corpus, fixed again, and swept
(phases 0–10 plus the nits sweep, all on `main`). The pipeline's working files are the
last thing it produces — and a consultant cannot hand a client a working file. Phase 11
builds the handover.

> **Status: phase 11 is COMPLETE on this branch** — read `PROGRESS_PHASE_11.md` for the
> verdict and the record. The brief below is kept as built. What remains of the roadmap
> is phase 12 (the practice view), best deferred until a third engagement gives it rows
> to show; it starts on the owner's word. One standing rule for any future runner's
> brief, learned twice in one day: script every human gate, and **never overwrite an
> existing scratchpad file — create new helper files**.

---

## Already on `main` — do not rebuild, do not re-run

Eight commands, 249 tests, the client-data guard, two corpora (`fixtures/acme-d2c`
synthetic, `fixtures/austin-po` real and provenance-pinned), two engagements on disk, and
the phase records through `PROGRESS_PHASE_10.md`.

## Your assignment

**Build `/handover <client>` — the ninth command: render what the client accepted into
the document a human actually sends.** The owner fixed the flow before the build; it is
binding:

1. **Preconditions.** `recommendation.md` exists and `practice/tracker.csv` holds an
   `accepted` or `modified` row for this client. No recorded outcome → stop and say "run
   `/outcome <client>` first". The handover renders what the client **chose**, never what
   was merely proposed.
2. **Draft `engagements/<client>/handover.md`** from the recommendation, the
   investigation and the tracker: the accepted option with its figures and sources, its
   honest caveats and `wrong_if` lines, and one-liners for the options set aside. Keep
   the `- Ceiling:` / `- Movement:` line format so the checker's strongest rules bind.
3. **Gate it**: `tools/check_recommendation.py` on `handover.md` must exit 0 — no figure
   enters at the last mile that the record does not hold.
4. **Always write `engagements/<client>/handover.html`** — same content, styled, plain
   stdlib file write. Works on every clone; the human prints it to PDF from a browser.
5. **Check for `lualatex` on PATH** (one check — MiKTeX is the bundle, `lualatex` the
   program inside it). Found → fill `templates/handover.tex`, compile, **visually read
   the PDF**, fix and recompile until clean — the reference repo's mandatory inspection,
   non-skippable (`docs/REFERENCE_PATTERN.md` §5). Not found → one line in the report
   ("PDF skipped — install MiKTeX for the typeset version; the HTML prints to PDF from
   a browser"), never a blocking question, never a failed run.
6. **Hand-off**: name the files; a human sends them. The command sends nothing, ever.

Design rails, owner-confirmed: render, never rewrite — no new figures, no new arguments;
"not a report generator" is load-bearing (`BUILD_PLAN.md:227`); the LaTeX template stays
deliberately plain (the reference repo's recorded pitfalls are font/package exotica);
no new dependency — markdown and HTML are stdlib writes, the PDF lights up only where
a TeX distribution already exists.

### The standard, unchanged

A command-file build carries fresh-context gate runs — blank `general-purpose` subagents,
never forks, `model: "opus"`, whitelist and scripted answers in the prompt, graded
afterwards. The gates: a real `/outcome meridian` (the accepted row the handover needs,
and a live test of the nits-sweep `/outcome` changes), then the `/handover meridian`
cold run end to end, with an adversarial proof that an invented figure in a handover
draft fails the checker. Tier-1 review before the PR (`codex exec -m gpt-6.2-sol`).

## Read in this order

| # | File | Why |
|---|---|---|
| 1 | `CLAUDE.md` | The rules, including which model a subagent runs on |
| 2 | `BUILD_PLAN.md` §"After phase 5" | Why the handover exists and its boundaries |
| 3 | `docs/REFERENCE_PATTERN.md` §5 | The compile-and-look rule this copies |
| 4 | `RUNBOOK.md` | The build loop, gates, fail-stop rules |
| 5 | `AGENTS.md` | What a reviewer judges this on |

## The rules that have not changed

1. **Client data never enters git** — everything the command writes lands under
   `engagements/`, which is gitignored; the template under `templates/` is product and
   is tracked.
2. **No number without a source** (`BUILD_PLAN.md` §3) — the checker run on `handover.md`
   is this rule's last-mile enforcement.
3. **Keep shell commands short**; commit with `git commit -F .git/COMMIT_MSG`; never
   write file contents through the shell.
4. **Work on `phase-11-handover`, never `main`.** Micro commits — one small coherent
   change each (owner's instruction for this phase). The owner merges.
5. **The harness never contacts anyone.** The handover is drafted; a human sends it.
6. `CLAUDE.md` wins over this file where they differ.

## When you are done

1. `PROGRESS_PHASE_11.md` — RUNBOOK format: verdict paragraph first, gate runs graded,
   findings-from-review dispositioned.
2. `RUN_REPORT.md` — append the phase.
3. Tests green, guard re-proved, tier-1 review run and dispositioned.
4. Branch pushed; PR opened; no merge to `main`.

Open with one paragraph: **can an engagement that recorded an acceptance hand its client
a document?** Answer it with the `/handover meridian` gate run, not an opinion.
