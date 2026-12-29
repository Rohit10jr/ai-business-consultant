# ai-business-consultant

A Claude Code harness that runs a consulting engagement end to end.

Take a vague client pain, sharpen it into one answerable question with a measurable
baseline, read the client's own document corpus, surface candidate findings they did not
know were there, rank them, build the case on the top few, have a second agent attack it,
record what the client actually accepted — and hand them a document built from exactly
that, nothing more.

**Status: complete.** Ten commands, 282 tests, a client-data guard with CI teeth, two
test corpora (one synthetic, one built from 57,804 real public purchase-order lines,
provenance-pinned), and one demonstration engagement carried through the whole arc —
including a review round that killed an over-claim before any client would have seen it.
Every phase was built by one agent, cold-run by fresh ones, reviewed by a different
model, and merged by a human.

## What it is not

- Not a chatbot
- Not a report generator
- Not an autonomous agent — a human triggers every command
- Not a thing that talks to your client. It drafts; you present

## The pipeline

```
/setup       practice profile — domains, frameworks, past engagements
/scope       vague pain -> ONE answerable question + a recorded BASELINE
/discover    read the client corpus -> surface candidate findings
/rank        score findings: impact × confidence × fixability
/investigate build the case on the top N, with evidence shown
/synthesize  the "so what" -> recommendation with 2-3 options
/review      adversarial agent tries to kill the recommendation
/outcome     accepted / modified / rejected -> calibrates the next engagement
/handover    render what the client ACCEPTED -> markdown + HTML + typeset PDF
/practice    the mirror: what your practice has learned, honest at small n
```

Nothing chains automatically. Each command finishes, reports, and suggests the next one.
`/setup` and `/practice` run across engagements; the other eight run per client.

## The idea

The client hands over forty files — P&L, order exports, contracts, interview transcripts —
and does not know what is in them. That is why they hired someone.

An agent that reads all of it and surfaces *"discount codes are stacking on 8% of orders"*
is doing real discovery. The client could not have listed that upfront, which is the test.

## Two rules that shape everything

**No number without a source.** Every figure traces to a document, a query executed in
that run, or a named interview, with the source shown. A figure that cannot be traced is
removed, not softened. Four validators enforce this mechanically, all the way to the
handover PDF; an ungrounded figure in a business case is a decision someone makes with
money.

**Client data never enters git.** `engagements/` is gitignored from the first commit,
before any real corpus exists; the tracker and the practice view, which carry client
names, are ignored and guard-checked wherever they sit; CI fails if anything
client-shaped is ever staged, tracked, or found in history.

## Running it

Clone, open in Claude Code, and run `/setup`. Python 3.11+ with the standard library
does everything except two optional extras: `openpyxl`/`pypdf` for spreadsheet and PDF
corpora, and a TeX distribution (MiKTeX, TeX Live) if you want `/handover`'s typeset
PDF — without one it still produces markdown and print-ready HTML, and says so in one
line. Your engagement data stays on your machine by construction.

## Documentation

| File | What it is |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Agent brief — rules, stack, reviewer policy |
| [`BUILD_PLAN.md`](BUILD_PLAN.md) | Architecture, command surface, the grounding contract |
| [`AGENTS.md`](AGENTS.md) | Reviewer brief — what to check, and the trap shapes |
| [`RUN_REPORT.md`](RUN_REPORT.md) | The build's narrative, phase by phase |
| [`docs/WORKED_EXAMPLE.md`](docs/WORKED_EXAMPLE.md) | One engagement end to end, with real output shapes |
| [`docs/CONSULTING_METHOD.md`](docs/CONSULTING_METHOD.md) | The domain — what consultants do, as an algorithm |
| [`docs/REFERENCE_PATTERN.md`](docs/REFERENCE_PATTERN.md) | The architecture lessons this copies, distilled |
| [`fixtures/README.md`](fixtures/README.md) | The test corpora and the flawed investigation `/review` must kill |

## Prior art

The architecture is lifted from a working harness in a different domain, not invented: a
job-application framework built on Claude Code — same shape, different nouns.
[`docs/REFERENCE_PATTERN.md`](docs/REFERENCE_PATTERN.md) distils what transfers.

## License

[MIT](LICENSE).
