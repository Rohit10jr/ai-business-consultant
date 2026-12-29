"""practice_view.py: deterministic, supersession-aware, and honest at small n.

The thin case is the product's common case - every cloning user starts at zero rows -
so the honesty rules are tested as first-class behaviour, not as edge cases. Test data
is constructed here; no fixture ceremony."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOL = REPO_ROOT / "tools" / "practice_view.py"
sys.path.insert(0, str(REPO_ROOT / "tools"))
import practice_view as pv  # noqa: E402

HEADER = ",".join(pv.HEADER)


def row(recorded_on="2026-01-01", client="c1", sector="D2C apparel", ftype="supplier",
        outcome="accepted", slug="s1", notes=""):
    return (f"{recorded_on},{client},{sector},mid,margin diagnosis,B,{slug},{ftype},"
            f"established,{outcome},,{notes}")


def write_inputs(tmp, rows, frameworks_text=""):
    tracker = Path(tmp) / "tracker.csv"
    tracker.write_text(HEADER + "\n" + "\n".join(rows) + ("\n" if rows else ""),
                       encoding="utf-8")
    fw = Path(tmp) / "frameworks.md"
    fw.write_text(frameworks_text, encoding="utf-8")
    return tracker, fw


def view_of(tmp, rows, frameworks_text=""):
    tracker, fw = write_inputs(tmp, rows, frameworks_text)
    resolved, problems = pv.read_rows(tracker)
    view, _flags = pv.build_view(resolved, problems, fw)
    return view


def flags_of(tmp, rows, frameworks_text=""):
    tracker, fw = write_inputs(tmp, rows, frameworks_text)
    resolved, problems = pv.read_rows(tracker)
    _view, flags = pv.build_view(resolved, problems, fw)
    return flags


class HonestyTests(unittest.TestCase):
    def test_under_three_decided_rows_gets_no_percentage(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row(), row(outcome="rejected", slug="s2")])
            self.assertIn("too few rows to mean anything yet", view)
            self.assertNotIn("% of decided rows landed", view)

    def test_three_decided_rows_earn_the_rate_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row(slug=f"s{i}") for i in range(2)]
                                + [row(outcome="rejected", slug="s3")])
            self.assertIn("67% of decided rows landed", view)

    def test_missed_rows_are_not_in_the_decided_denominator(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row(slug=f"s{i}") for i in range(2)]
                                + [row(outcome="missed", slug="s3")])
            self.assertIn("too few rows to mean anything yet", view)
            self.assertIn("1 missed", view)

    def test_under_ten_total_rows_carries_the_early_banner(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn("**Early view.**", view_of(tmp, [row()]))

    def test_ten_rows_drop_the_early_banner(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(slug=f"s{i}") for i in range(10)]
            self.assertNotIn("**Early view.**", view_of(tmp, rows))

    def test_no_tracker_and_empty_tracker_say_so_plainly(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, fw = write_inputs(tmp, [])
            no_file, _ = pv.build_view(None, [], fw)
            self.assertIn("No `practice/tracker.csv` yet", no_file)
            self.assertIn("holds no rows yet", view_of(tmp, []))

    def test_an_unknown_outcome_is_reported_not_swallowed(self):
        # Phase-12 tier-1 review: a typo outcome vanished from the breakdowns while
        # still counting in the headline - the totals silently disagreed.
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row(), row(outcome="wat", slug="s2")])
            self.assertIn("2 surviving row(s)", view)
            self.assertIn("outcome the tracker does not define", view)
            self.assertIn("'wat'", view)


class SupersessionTests(unittest.TestCase):
    def test_a_corrected_acceptance_counts_as_its_correction(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(outcome="accepted"),
                    row(recorded_on="2026-01-05", outcome="rejected",
                        notes="supersedes 2026-01-01 s1")]
            view = view_of(tmp, rows)
            self.assertIn("0 accepted, 0 modified, 1 rejected", view)

    def test_an_ambiguous_key_excludes_all_matches_and_says_so(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(outcome="accepted"),            # same day, same slug, option B
                    row(outcome="rejected"),            # ambiguous twin
                    row(recorded_on="2026-01-05", outcome="modified",
                        notes="supersedes 2026-01-01 s1")]
            view = view_of(tmp, rows)
            self.assertIn("Supersession problems", view)
            self.assertIn("ambiguous", view)
            self.assertIn("0 accepted, 1 modified, 0 rejected", view)

    def test_a_chain_of_corrections_leaves_only_the_last(self):
        # Phase-12 tier-1 review's construction: B corrects A, C corrects B - the old
        # resolver kept B alive (corrections could not be targets) and counted twice.
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(outcome="accepted"),
                    row(recorded_on="2026-01-05", outcome="rejected",
                        notes="supersedes 2026-01-01 s1"),
                    row(recorded_on="2026-01-09", outcome="modified",
                        notes="supersedes 2026-01-05 s1")]
            view = view_of(tmp, rows)
            self.assertIn("1 surviving row(s)", view)
            self.assertIn("0 accepted, 1 modified, 0 rejected", view)
            self.assertNotIn("Supersession problems", view)

    def test_an_unmatched_key_is_named_not_silent(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(), row(recorded_on="2026-01-05", outcome="rejected", slug="s1",
                               notes="supersedes 2025-12-31 nothing")]
            view = view_of(tmp, rows)
            self.assertIn("matches no earlier row", view)
            self.assertIn("2 surviving row(s)", view)

    def test_a_correction_only_reaches_backward(self):
        # The rule says a correction replaces an EARLIER row; a later row with the
        # same key is untouched.
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(recorded_on="2026-01-05", outcome="rejected",
                        notes="supersedes 2026-01-07 s1"),
                    row(recorded_on="2026-01-07", outcome="accepted")]
            view = view_of(tmp, rows)
            self.assertIn("matches no earlier row", view)
            self.assertIn("1 accepted", view)


class CalibrationEchoTests(unittest.TestCase):
    FRAMEWORKS = ("## Calibration\n\n"
                  "| finding type | rows | accepted | modified | rejected | missed | fixability adjustment |\n"
                  "|---|---|---|---|---|---|---|\n"
                  "| supplier | 1 | 1 | 0 | 0 | 0 | +8 |\n")

    def test_table_echoed_and_fresh_when_counts_agree(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row()], self.FRAMEWORKS)
            self.assertIn("`supplier`: adjustment +8, earned by 1 row(s)", view)
            self.assertNotIn("does not match the tracker", view)

    def test_staleness_flagged_when_tracker_outgrows_the_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row(), row(slug="s2", recorded_on="2026-02-01")],
                           self.FRAMEWORKS)
            self.assertIn("does not match the tracker", view)

    def test_a_flipped_outcome_at_equal_row_count_is_still_a_mismatch(self):
        # Phase-12 tier-1 review: one row, accepted -> rejected by correction; the row
        # count stays 1 while the adjustment's basis flips. Sum-comparison missed it.
        with tempfile.TemporaryDirectory() as tmp:
            rows = [row(outcome="accepted"),
                    row(recorded_on="2026-01-05", outcome="rejected",
                        notes="supersedes 2026-01-01 s1")]
            view = view_of(tmp, rows, self.FRAMEWORKS)
            self.assertIn("does not match the tracker", view)

    def test_a_zero_adjustment_row_is_parsed(self):
        fw = self.FRAMEWORKS.replace("| +8 |", "| 0 |")
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row()], fw)
            self.assertIn("`supplier`: adjustment 0, earned by 1 row(s)", view)

    def test_a_row_shaped_line_outside_the_calibration_section_is_ignored(self):
        fw = ("## Notes\n\n| headcount | 9 | 9 | 0 | 0 | 0 | +9 |\n\n" + self.FRAMEWORKS)
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row()], fw)
            self.assertNotIn("headcount", view)

    def test_the_denominator_difference_is_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            view = view_of(tmp, [row()], self.FRAMEWORKS)
            self.assertIn("Calibration counts `missed` with `accepted`", view)


class CliTests(unittest.TestCase):
    def test_deterministic_byte_for_byte_and_lf_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            tracker, fw = write_inputs(tmp, [row(), row(outcome="missed", slug="s2")])
            out = Path(tmp) / "view.md"
            args = [sys.executable, str(TOOL), "--tracker", str(tracker),
                    "--frameworks", str(fw), "--out", str(out)]
            r = subprocess.run(args, check=True, capture_output=True, text=True)
            first = out.read_bytes()
            # LF everywhere: byte-for-byte must hold across platforms, not per host
            # (phase-12 tier-1 review).
            self.assertNotIn(b"\r\n", first)
            subprocess.run(args, check=True, capture_output=True)
            self.assertEqual(first, out.read_bytes())
            # The pointer flags are the tool's own state on stdout - what /practice's
            # conditions bind to, so untrusted view text cannot steer them.
            self.assertIn("pointer: early-view", r.stdout)
            self.assertIn("pointer: missed-rows", r.stdout)
            self.assertNotIn("pointer: stale-calibration", r.stdout)

    def test_pointer_flags_match_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            flags = flags_of(tmp, [row()])
            self.assertIn("early-view", flags)
            self.assertNotIn("missed-rows", flags)
            flags = flags_of(tmp, [row(outcome="missed", slug=f"s{i}") for i in range(10)])
            self.assertNotIn("early-view", flags)
            self.assertIn("missed-rows", flags)

    def test_wrong_header_is_a_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            tracker = Path(tmp) / "tracker.csv"
            tracker.write_text("a,b,c\n1,2,3\n", encoding="utf-8")
            r = subprocess.run([sys.executable, str(TOOL), "--tracker", str(tracker),
                                "--frameworks", str(Path(tmp) / "fw.md"),
                                "--out", str(Path(tmp) / "v.md")],
                               capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("header is not the tracker's", r.stderr + r.stdout)


if __name__ == "__main__":
    unittest.main()
