"""Shape the committed raw snapshot into the client corpus. Deterministic: same raw,
same bytes out, every time. The big line export is derived on demand (gitignored) so the
20 MB snapshot is not committed twice; run this before copying the corpus into an
engagement. Usage: python fixtures/austin-po/build.py
"""
import csv
import hashlib
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw" / "austin_po_lines_2022plus_snapshot_2026-12-28.csv"
EXPORT = HERE / "corpus" / "purchasing" / "po_lines_export.csv"
SUMMARY = HERE / "corpus" / "finance" / "spend_summary_monthly.csv"

# The export's authoritative digest. If the raw file or this script changes behaviour,
# the test that checks this fails - the corpus is evidence, not a moving target.
EXPORT_SHA256 = "8eff1db077bffc8031d1b317c8fb8d61885189087cc00f1fff0a667f590d7f25"


def build() -> dict:
    rows = list(csv.DictReader(open(RAW, newline="", encoding="utf-8")))
    header = list(rows[0].keys())

    EXPORT.parent.mkdir(parents=True, exist_ok=True)
    with open(EXPORT, "w", newline="\n", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow([r[c] for c in header])

    monthly = defaultdict(lambda: [0, 0.0, 0.0])
    for r in rows:
        month = r["award_date"][:7]
        amt = float(r["itm_tot_am"]) if r["itm_tot_am"].strip() else 0.0
        qty = float(r["quantity"]) if r["quantity"].strip() else 0.0
        m = monthly[month]
        m[0] += 1
        if qty > 0:
            m[1] += amt
        else:
            m[2] += amt
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    with open(SUMMARY, "w", newline="\n", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "po_lines", "goods_spend", "service_or_noqty_spend", "total_spend"])
        for month in sorted(monthly):
            n, g, s = monthly[month]
            w.writerow([month, n, f"{g:.2f}", f"{s:.2f}", f"{g + s:.2f}"])

    return {
        "rows": len(rows),
        "export_sha256": hashlib.sha256(EXPORT.read_bytes()).hexdigest(),
        "summary_sha256": hashlib.sha256(SUMMARY.read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    info = build()
    print(f"rows: {info['rows']}")
    print(f"export sha256: {info['export_sha256']}")
    print(f"summary sha256: {info['summary_sha256']}")
    print("export digest matches pin" if info["export_sha256"] == EXPORT_SHA256
          else "WARNING: export digest does not match the pin in build.py")
