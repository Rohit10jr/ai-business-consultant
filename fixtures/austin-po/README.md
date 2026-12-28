# austin-po — a real corpus, snapshotted

Unlike `acme-d2c`, nothing here is generated. `raw/` is a verbatim snapshot of a real,
public, continuously updated dataset; the corpus files are shaped from it by `build.py`
without changing a number. The answers in `EXPECTED.md` were found by analysis, not
planted — neither the data nor its flaws were designed around the harness, which is the
point of phase 9.

## Provenance

- **Source**: City of Austin open data portal — "Purchase Order Quantity Price detail for
  Commodity Goods procurements", dataset `3ebq-e9iz`, via the Socrata SODA API at
  `https://data.austintexas.gov/resource/3ebq-e9iz.csv`. Real purchase orders of a real
  city, including real vendor names and real master-agreement ids.
- **Licence**: the dataset's own metadata states no licence; Austin's portal-wide terms
  (https://datahub.austintexas.gov/stories/s/ranj-cccq) say datasets are public domain
  unless otherwise noted and request credit to the City of Austin as the source. This
  README is that credit, and the portal-wide default governs because the dataset notes
  nothing else (tier-1 review of phase 9 checked both pages).
- **Slice**: `award_date >= '2022-01-01'`, all commodities, ordered by Socrata's internal
  `:id`, fetched in two pages (`$limit=50000`, offsets 0 and 50000) on **2026-12-28**.
  The upstream dataset updates (its `data_build_date` was 2026-12-14); a re-download will
  NOT reproduce this file. The committed snapshot is the source of truth.
- **Integrity at download**: 57,804 rows, 21 columns; per-year line counts and spend match
  the server's own aggregates (2022: 10,608 / $271,098,546.85 … 2026: 12,984 /
  $327,750,795.85).
- **Canonical bytes**: the download arrived with CRLF line endings (sha256 began
  `0189cd72090a8832`) and was staged one commit before this directory's `.gitattributes`
  existed, so git normalised the blob to LF — the committed, checked-out form, stable
  everywhere under the `-text` rule, has sha256 beginning `8eff1db077bffc80` and is
  byte-identical to `build.py`'s pinned export (same rows, same figures; line endings are
  the only thing normalisation touched; caught by the pin test in phase 10's first hour).

## The mess is the point

Kept exactly as downloaded: 8 exact duplicate rows; 33,244 lines with `quantity <= 0` or
no quantity at all, and no unit of measure (service and lump-sum lines — any naive per-unit arithmetic that
includes them is wrong); 8,626 lines with no `master_agreement` (spot buys); one line
with no quantity or unit price; 144 lines with no state; free-text
`extended_description` carrying specifications (kVA ratings, sizes) that structured
columns do not.

## The engagement fiction

The client in `corpus/` docs and interviews is a fictional municipal services
organisation written *around* this data; the transactions, vendors and agreements are
Austin's real public records. The interviews and policy documents are invented context —
they carry the client's concerns, never the analysis's answers.

## Rules

- `EXPECTED.md` is the answer key, derived grader-side with queries before any command
  ran. **No running context may read it** — same contamination rule as `acme-d2c`.
- `build.py` shapes `corpus/` from `raw/` deterministically; tests compare byte-for-byte.
- `raw/` is never edited. A number that looks wrong in it is a finding, not a defect.
