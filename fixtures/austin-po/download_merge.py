"""Merge the two downloaded pages into one raw snapshot and print integrity stats."""
import csv
import hashlib
from pathlib import Path

BASE = Path("scratch/phase9")
OUT = Path("fixtures/austin-po/raw")
OUT.mkdir(parents=True, exist_ok=True)
out_path = OUT / "austin_po_lines_2022plus_snapshot_2026-12-28.csv"

rows = []
header = None
for name in ("dl_p0.csv", "dl_p1.csv"):
    with open(BASE / name, newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        h = next(r)
        if header is None:
            header = h
        assert h == header, f"header mismatch in {name}"
        rows.extend(r)

print(f"columns ({len(header)}): {header}")
print(f"rows: {len(rows)}")

# Integrity: exact duplicates, nulls per column, award_date range, spend by year.
dupes = len(rows) - len({tuple(r) for r in rows})
print(f"exact duplicate rows: {dupes}")

idx = {c: i for i, c in enumerate(header)}
nulls = {c: sum(1 for r in rows if not r[idx[c]].strip()) for c in header}
print("nulls:", {c: n for c, n in nulls.items() if n})

years = {}
for r in rows:
    y = r[idx["award_date"]][:4]
    amt = float(r[idx["itm_tot_am"]] or 0)
    n, s = years.get(y, (0, 0.0))
    years[y] = (n + 1, s + amt)
for y in sorted(years):
    print(y, years[y][0], f"{years[y][1]:.2f}")

neg_qty = sum(1 for r in rows if r[idx["quantity"]].strip() and float(r[idx["quantity"]]) <= 0)
neg_amt = sum(1 for r in rows if r[idx["itm_tot_am"]].strip() and float(r[idx["itm_tot_am"]]) < 0)
print(f"lines with qty<=0: {neg_qty}; lines with negative amount: {neg_amt}")

with open(out_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(rows)
size = out_path.stat().st_size
digest = hashlib.sha256(out_path.read_bytes()).hexdigest()
print(f"written {out_path} ({size:,} bytes) sha256={digest[:16]}...")
