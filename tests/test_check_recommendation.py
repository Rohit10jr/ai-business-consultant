"""check_recommendation.py: figures come from the investigation, the baseline, or shown
arithmetic; ceilings are rupees from recoverable_at_most; movements are recomputed ratios
and never a sum of movements. Inputs are hand-written - phase 6 runs nothing."""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import check_recommendation as c  # noqa: E402

SCOPE = "# Scope\n\nquestion:   q\nbaseline:   19.72% contribution margin, Q1 FY26 (Jan-Mar 2026, inclusive)\n"


def cause(rupees, num_delta, den_delta, from_pct, to_pct, evidence=()):
    return {
        "reverified": [], "decompositions": "n/a - x", "counter_hypotheses": [],
        "allocation_pairs": [], "evidence": [{"value": v} for v in evidence],
        "recoverable_at_most": {"value": rupees, "unit": "rupees"},
        "baseline_movement_at_most": {
            "numerator_from": 124540.03, "numerator_to": round(124540.03 + num_delta, 2), "numerator_delta": num_delta,
            "denominator_from": 631425.85, "denominator_to": round(631425.85 + den_delta, 2), "denominator_delta": den_delta,
            "from": from_pct, "to": to_pct, "delta": round(to_pct - from_pct, 2), "unit": "pts of contribution margin",
        },
    }


# Acme's Supplier B cause by hand (+5.02), and a second, smaller cause that moves only
# the numerator (+2.15). Their movements do not add: jointly they are +6.98, not +7.17.
INV = {
    "investigations": {
        "supplier-b": cause(46121.67, 46121.67, 58370.00, 19.72, 24.74, evidence=[9.93, 14.75]),
        "meta": cause(13537.11, 13537.11, 0.0, 19.72, 21.87),
    }
}


class FigureTests(unittest.TestCase):
    def test_recorded_figures_pass(self):
        text = "Supplier B is worth 46,121.67 rupees; the margin moves 19.72% to 24.74%, +5.02 pts."
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_unrecorded_figure_fails(self):
        errors = c.check("The fix is worth 4.1 pts of margin.", INV, SCOPE)
        self.assertTrue(any("'4.1'" in e for e in errors), errors)

    def test_baseline_date_tokens_are_not_figures(self):
        errors = c.check("This saves 26% of something unsupported.", INV, SCOPE)
        self.assertTrue(any("'26'" in e for e in errors), errors)

    def test_the_drafted_date_line_is_not_a_figure(self):
        # The sweep's template change: every document opens with a drafted-on date.
        text = "Drafted 2026-12-29, from the investigation as of that date.\n"
        self.assertEqual(c.check(text, INV, SCOPE), [])


class ArithmeticTests(unittest.TestCase):
    def test_arithmetic_result_is_computed_not_trusted(self):
        text = "Worth 100 pts.\n\n## Arithmetic\n\n- 100 = 9.93 + 14.75\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("the terms make 24.68" in e for e in errors), errors)

    def test_arithmetic_over_an_unrecorded_term_fails(self):
        text = "Worth 14.03 pts.\n\n## Arithmetic\n\n- 14.03 = 9.93 + 4.1\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("not recorded figures" in e for e in errors), errors)


class CeilingTests(unittest.TestCase):
    def test_rupee_ceiling_from_recoverable_passes(self):
        text = "### Option A — x\n- Ceiling: ₹46,121.67 [S · recoverable_at_most]\n"
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_ceiling_in_points_is_rejected_even_when_the_number_exists(self):
        # 5.02 is a real movement figure; it still may not be called a ceiling.
        text = "### Option A — x\n- Ceiling: 5.02 pts of contribution margin\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("stated in points or percent" in e for e in errors), errors)

    def test_frozen_denominator_figure_cannot_be_a_ceiling(self):
        # 46,121.67 / 631,425.85 = 7.30: the phase 3-5 bug, written out.
        text = "### Option A — x\n- Ceiling: 7.30 pts [Arithmetic]\n\n## Arithmetic\n\n- 7.30 = 100 × 46,121.67 / 631,425.85\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("stated in points or percent" in e for e in errors), errors)

    def test_ceiling_from_a_finding_magnitude_fails(self):
        text = "### Option A — x\n- Ceiling: ₹14.75\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("not a recoverable_at_most value" in e for e in errors), errors)

    def test_rupee_ceilings_add(self):
        text = ("### Option B — x\n- Ceiling: ₹59,658.78 [Arithmetic]\n\n## Arithmetic\n\n"
                "- 59,658.78 = 46,121.67 + 13,537.11\n")
        self.assertEqual(c.check(text, INV, SCOPE), [])


class MovementTests(unittest.TestCase):
    def test_single_cause_movement_from_the_record_passes(self):
        text = "### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: 19.72% → 24.74% (+5.02 pts) [S · baseline_movement_at_most]\n"
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_a_joint_recomputation_that_coincides_with_the_sum_is_innocent(self):
        # Phase 10's end-state gate: with an unchanged shared denominator, the correct
        # joint delta EQUALS the sum of the single deltas; the ban is for adding instead
        # of recomputing, so a figure that also traces to a shown joint division passes.
        inv = {"investigations": {
            "a": dict(cause(1000.0, -13148.06 * 1726, 0.0, 22385.39, 9237.32), claim_strength="established"),
            "b": dict(cause(2000.0, -2117.89 * 1726, 0.0, 22385.39, 20267.50), claim_strength="established"),
        }}
        for slug in ("a", "b"):
            m = inv["investigations"][slug]["baseline_movement_at_most"]
            m["scale"] = 1
            m["unit"] = "$ per unit"
            m["numerator_from"] = 38637176.83
            m["numerator_to"] = round(m["numerator_from"] + m["numerator_delta"], 2)
            m["denominator_from"] = m["denominator_to"] = 1726.0
        inv["overlaps"] = [{"a": "a", "b": "b", "shared_rows": 0, "shared_recoverable": 0,
                            "basis": "disjoint money", "query": "scratch/x/overlap.py",
                            "query_text": "import csv", "rows_in": 1, "rows_out": 0}]
        text = ("### Option B — x\n- Acts on: `a`, `b`\n- Ceiling: $3,000.00 [Arithmetic]\n"
                "- Movement: 22,385.39 → 7,119.44 (-15,265.95 $ per unit) [Arithmetic]\n\n"
                "## Arithmetic\n\n- 3,000.00 = 1,000.00 + 2,000.00\n"
                "- 7,119.44 = (38,637,176.83 - 22,693,551.56 - 3,655,478.14) / 1,726\n"
                "- -15,265.95 = 7,119.44 - 22,385.39\n")
        self.assertEqual(c.check(text, inv, SCOPE), [])
        # A bare sum of the recorded deltas with no joint division behind it stays banned
        # (the recorded deltas are -13,148.07 and -2,117.89; their sum is -15,265.96).
        text = ("### Option B — x\n- Ceiling: $3,000.00 [Arithmetic]\n"
                "- Movement: -15,265.96 $ per unit [stated]\n\n"
                "## Arithmetic\n\n- 3,000.00 = 1,000.00 + 2,000.00\n")
        errors = c.check(text, inv, SCOPE)
        self.assertTrue(any("do not add" in e for e in errors), errors)

    def test_one_causes_zero_delta_never_excuses_anothers_missing_term(self):
        # Tier-1 review of phase 10: a global zero-delta exception let a frozen-
        # denominator ratio for the supplier cause borrow meta's zero denominator delta.
        text = ("### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: +7.09 pts [Arithmetic]\n\n"
                "## Arithmetic\n\n- 7.09 = 100 × (124,540.03 + 46,121.67) / 631,425.85 − 19.72\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(errors, "the supplier cause's denominator delta is 58,370 and must appear")

    def test_a_bare_sum_cannot_launder_through_a_cancelling_joint_term(self):
        # Tier-1 review of phase 10: `sum + joint - joint` made the forbidden bare sum
        # inherit jointness under the old any-term rule.
        text = ("### Option B — x\n- Ceiling: ₹59,658.78 [Arithmetic]\n"
                "- Movement: +7.17 pts [Arithmetic]\n\n## Arithmetic\n\n"
                "- 59,658.78 = 46,121.67 + 13,537.11\n"
                "- 26.70 = 100 × (124,540.03 + 46,121.67 + 13,537.11) / (631,425.85 + 58,370.00)\n"
                "- 7.17 = 5.02 + 2.15 + 26.70 - 26.70\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("do not add" in e for e in errors), errors)

    def test_a_per_unit_movement_cannot_be_relabelled_as_points(self):
        # Tier-1 review of phase 10: a scale-1 "$ per unit" value claimed as "points of
        # the baseline" passed on numeric coincidence.
        inv = {"investigations": {"cut": dict(cause(1000.00, -2148.00, 0.0, 19.72, 19.38),
                                              claim_strength="established")}}
        m = inv["investigations"]["cut"]["baseline_movement_at_most"]
        m["scale"] = 1
        m["unit"] = "$ per unit"
        errors = c.check("The fix is worth 0.34 pts of the baseline.", inv, SCOPE)
        self.assertTrue(any("stated as points of the baseline" in e for e in errors), errors)

    def test_sum_of_two_movements_is_rejected(self):
        # 5.02 + 2.15 = 7.17: the second-order bug TASK.md names.
        text = ("### Option B — x\n- Ceiling: ₹59,658.78 [Arithmetic]\n- Movement: +7.17 pts [Arithmetic]\n\n"
                "## Arithmetic\n\n- 59,658.78 = 46,121.67 + 13,537.11\n- 7.17 = 5.02 + 2.15\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("do not add" in e for e in errors), errors)

    def test_joint_recomputation_from_both_terms_passes(self):
        # (124,540.03 + 46,121.67 + 13,537.11) / (631,425.85 + 58,370.00 + 0) = 26.70%; +6.98 pts.
        text = ("### Option B — x\n- Ceiling: ₹59,658.78 [Arithmetic]\n"
                "- Movement: 19.72% → 26.70% (+6.98 pts) [Arithmetic]\n\n## Arithmetic\n\n"
                "- 59,658.78 = 46,121.67 + 13,537.11\n"
                "- 26.70 = 100 × (124,540.03 + 46,121.67 + 13,537.11) / (631,425.85 + 58,370.00)\n"
                "- 6.98 = 26.70 − 19.72\n")
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_movement_figure_from_nowhere_fails(self):
        text = "### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: +6.50 pts\n"
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("not a baseline_movement_at_most figure" in e for e in errors), errors)

    def test_frozen_denominator_ratio_is_not_a_movement(self):
        # Review blocker: any `/` counted as a recomputed ratio, so the old bug passed as a
        # Movement line. A rebuilt ratio starts from numerator_from and denominator_from
        # and adds a delta to each.
        text = ("### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: +7.30 pts [Arithmetic]\n\n"
                "## Arithmetic\n\n- 7.30 = 100 × 46,121.67 / 631,425.85\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("not a baseline_movement_at_most figure or a ratio" in e for e in errors), errors)
        text = ("### Option A — x\n- Movement: 100 pts [Arithmetic]\n\n## Arithmetic\n\n- 100 = 100 × 631,425.85 / 631,425.85\n")
        self.assertTrue(c.check(text, INV, SCOPE))

    def test_points_of_the_baseline_in_prose_are_policed(self):
        # Review blocker, second half: narrative "7.30% of revenue" backed by Arithmetic.
        text = ("Supplier B is worth 7.30% of revenue.\n\n## Arithmetic\n\n- 7.30 = 100 × 46,121.67 / 631,425.85\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("stated as points of the baseline" in e for e in errors), errors)
        text = ("Supplier B is worth 7.30 pts.\n\n## Arithmetic\n\n- 7.30 = 100 × 46,121.67 / 631,425.85\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(any("exists only through the Arithmetic section" in e for e in errors), errors)
        # A recorded decomposition term quoted in points is ordinary evidence.
        self.assertEqual(c.check("Supplier A accounts for 9.93 points of the rise.", INV, SCOPE), [])

    def test_negative_recorded_movement_grounds_its_own_quotation(self):
        # Phase 7, Finding 24: the sign was stripped from the token and the result
        # matched against signed values, so a recorded -0.34 could never ground the
        # verbatim "-0.34 pts" the claim sentence is required to quote.
        inv = {"investigations": {"cut": cause(1000.00, -2148.00, 0.0, 19.72, 19.38)}}
        text = "### Option A — x\n- Ceiling: ₹1,000.00\n- Movement: 19.72% → 19.38% (−0.34 pts)\n"
        self.assertEqual(c.check(text, inv, SCOPE), [])
        self.assertEqual(c.check("The baseline moves -0.34 pts under Option A.", inv, SCOPE), [])

    def test_an_explicit_sign_cannot_reverse_a_recorded_result(self):
        # Tier-1 review of phase 8: magnitude-only matching let "+0.34 pts" be grounded
        # by a recorded -0.34 - a document reversing a result while passing the checker.
        inv = {"investigations": {"cut": cause(1000.00, -2148.00, 0.0, 19.72, 19.38)}}
        errors = c.check("The baseline moves +0.34 pts under Option A.", inv, SCOPE)
        self.assertTrue(any("0.34" in e for e in errors), errors)
        # The unsigned prose form stays grounded by magnitude.
        self.assertEqual(c.check("The baseline falls 0.34 pts under Option A.", inv, SCOPE), [])

    def test_a_joint_movement_requires_its_pairs_at_zero(self):
        # Tier-1 review of phase 8: the combine rule lived in prose alone - an option
        # jointly recomputing a forbidden pair passed every mechanical check.
        inv = {
            "investigations": {
                "supplier-b": dict(cause(46121.67, 46121.67, 58370.00, 19.72, 24.74), claim_strength="established"),
                "meta": dict(cause(13537.11, 13537.11, 0.0, 19.72, 21.87), claim_strength="established"),
            },
            "overlaps": [{"a": "supplier-b", "b": "meta", "shared_rows": 11, "shared_recoverable": 754.40,
                          "basis": "both claim the contribution on the same returned lines",
                          "query": "scratch/acme/investigate/overlap.py", "query_text": "import csv\n...",
                          "rows_in": 5475, "rows_out": 11}],
        }
        text = ("### Option B — x\n- Acts on: `supplier-b`, `meta`\n- Ceiling: ₹59,658.78 [Arithmetic]\n"
                "- Movement: 19.72% → 26.70% (+6.98 pts) [Arithmetic]\n\n## Arithmetic\n\n"
                "- 59,658.78 = 46,121.67 + 13,537.11\n"
                "- 26.70 = 100 × (124,540.03 + 46,121.67 + 13,537.11) / (631,425.85 + 58,370.00)\n"
                "- 6.98 = 26.70 − 19.72\n")
        errors = c.check(text, inv, SCOPE)
        self.assertTrue(any("only a pair at 0 may be" in e for e in errors), errors)
        inv["overlaps"][0].update(shared_recoverable=0, shared_rows=11,
                                  basis="returns recover contribution; meta recovers ad spend - different money")
        self.assertEqual(c.check(text, inv, SCOPE), [])
        # An option listing both causes but sized on one alone makes no joint claim.
        inv["overlaps"][0]["shared_recoverable"] = 754.40
        text = ("### Option B — x\n- Acts on: `supplier-b`, `meta`\n- Ceiling: ₹46,121.67\n"
                "- Movement: 19.72% → 24.74% (+5.02 pts) [supplier-b · baseline_movement_at_most]\n")
        self.assertEqual(c.check(text, inv, SCOPE), [])

    def test_a_sign_does_not_invent_a_figure(self):
        inv = {"investigations": {"cut": cause(1000.00, -2148.00, 0.0, 19.72, 19.38)}}
        errors = c.check("The baseline moves -0.55 pts under Option A.", inv, SCOPE)
        self.assertTrue(any("0.55" in e for e in errors), errors)

    def test_comma_grouped_bare_figure_is_read_whole(self):
        # Phase 7, Finding 25: a grouped figure without a currency mark was read from
        # mid-number, so "46,121.67" became the figure-from-nowhere "121.67".
        text = "Supplier B is worth 46,121.67 across the quarter, moving 19.72% to 24.74%."
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_period_labels_on_a_movement_line_are_not_movement_figures(self):
        # Phase 7, Findings 24/25 section: every digit on a line carrying "pts" was
        # treated as a movement figure, so "Q1 FY26" was read as the movements 1 and 26.
        text = "### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: Q1 FY26 19.72% → 24.74% (+5.02 pts)\n"
        self.assertEqual(c.check(text, INV, SCOPE), [])

    def test_not_derivable_lines_are_legal_without_figures(self):
        # Phase 9, R5's blocker: the template allows "not derivable — <why>" on Movement
        # and Ceiling lines, and this checker refused every such line for carrying no
        # figure — so no legal document existed for an honestly underivable movement.
        text = ("### Option A — x\n- Acts on: `supplier-b`\n"
                "- Ceiling: not derivable — the cause lowers the metric; there is no excess cost to recover\n"
                "- Movement: not derivable — the baseline is dollars per unit and the record carries no movement\n")
        inv = {"investigations": {"supplier-b": dict(cause(46121.67, 46121.67, 58370.00, 19.72, 24.74),
                                                     claim_strength="established")}}
        self.assertEqual(c.check(text, inv, SCOPE), [])
        # A figure-free movement line that is NOT the not-derivable form still fails.
        text = "### Option A — x\n- Movement: to be confirmed\n"
        errors = c.check(text, inv, SCOPE)
        self.assertTrue(any("carries no figure" in e for e in errors), errors)

    def test_dollar_figures_are_first_class(self):
        # Phase 9 tier-1 review: "$9,999,999" in prose passed (the currency alternates
        # knew only ₹ and Rs), and "-$464.29" read positive (sign outside the pattern).
        inv = {"investigations": {"cut": dict(cause(1000.00, -2148.00, 0.0, 19.72, 19.38),
                                              claim_strength="established")}}
        errors = c.check("The prize is $9,999,999 according to nobody.", inv, SCOPE)
        self.assertTrue(any("9999999" in e for e in errors), errors)
        # A recorded negative, quoted with the sign before the mark, grounds itself...
        inv["investigations"]["cut"]["evidence"] = [{"value": -464.29}]
        self.assertEqual(c.check("The per-order effect is -$464.29 this quarter.", inv, SCOPE), [])
        # ...and cannot be quoted as its own reversal.
        errors = c.check("The per-order effect is +$464.29 this quarter.", inv, SCOPE)
        self.assertTrue(any("464.29" in e for e in errors), errors)

    def test_an_unsupported_cause_cannot_be_an_option(self):
        # Found by this phase's /synthesize gate run: the prose rule had no mechanical
        # teeth - the checker never read claim_strength, so an option built on an
        # unsupported cause (with the record's largest ceiling) would have passed.
        inv = {"investigations": {
            "supplier-b": dict(cause(46121.67, 46121.67, 58370.00, 19.72, 24.74), claim_strength="established"),
            "meta": dict(cause(13537.11, 13537.11, 0.0, 19.72, 21.87), claim_strength="unsupported"),
        }}
        text = "### Option A — x\n- Acts on: `meta`\n- Ceiling: ₹13,537.11\n"
        errors = c.check(text, inv, SCOPE)
        self.assertTrue(any("claim is unsupported" in e for e in errors), errors)
        text = "### Option A — x\n- Acts on: `supplier-b`\n- Ceiling: ₹46,121.67\n"
        self.assertEqual(c.check(text, inv, SCOPE), [])
        text = "### Option A — x\n- Acts on: `ghost-cause`\n- Ceiling: ₹46,121.67\n"
        errors = c.check(text, inv, SCOPE)
        self.assertTrue(any("no investigation entry" in e for e in errors), errors)

    def test_movement_from_a_non_ratio_arithmetic_line_fails(self):
        # An Arithmetic line without a division is not a recomputed ratio.
        text = ("### Option A — x\n- Ceiling: ₹46,121.67\n- Movement: +7.30 pts [Arithmetic]\n\n"
                "## Arithmetic\n\n- 7.30 = 5.02 + 2.28\n")
        errors = c.check(text, INV, SCOPE)
        self.assertTrue(errors, "a movement laundered through a non-ratio line must fail")


if __name__ == "__main__":
    unittest.main()
