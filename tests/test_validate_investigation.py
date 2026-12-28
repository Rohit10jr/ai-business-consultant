"""The investigation half of the validator: the counter-hypothesis rule, made mechanical.

It cannot tell whether an alternative was the *right* one to test. It can tell whether
every class of alternative was tested, whether each carries the query that decided it,
whether the decomposition sums to the change it claims to explain, whether every number
in the claim exists in the record, and whether the claim is worded no stronger than the
record supports.
"""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import validate_findings as v  # noqa: E402

Q = "scratch/acme/investigate/s/q01.py"


def fig(label="x", value=1.0, query=Q, **kw):
    f = {"label": label, "value": value, "unit": "%", "period": "Q1 FY26 (Jan-Mar 2026, inclusive)",
         "query": query, "query_text": "import csv\n...", "rows_in": 5475, "rows_out": 100, "join": "none"}
    f.update(kw)
    return f


def hyp(cls, status="ruled_out", **kw):
    h = {"hypothesis": f"{cls} alternative", "class": cls, "stated_by": "you",
         "would_be_true_if": "x > 5 points", "killed_if": "x < 1 point",
         "threshold_from": "one tenth of the 9.93-point rate effect the cause claims (9.93 ÷ 10)",
         "query": "scratch/acme/investigate/s/q02.py", "query_text": "import csv\n...",
         "rows_in": 5475, "rows_out": 42, "result": "x = 0.3 points", "status": status}
    if cls in ("mix", "common-cause"):
        h["field"] = "supplier"
    h.update(kw)
    return h


def decomposition(**kw):
    d = {
        "metric": "apparel return rate", "components_by": "supplier",
        "from": "Q3 FY24", "to": "Q2 FY26", "start": 11.85, "end": 26.60, "total_change": 14.75,
        "terms": [
            {"component": "Supplier A", "kind": "rate", "points": 3.04},
            {"component": "Supplier B", "kind": "rate", "points": 9.93},
            {"component": "all", "kind": "mix", "points": -0.03},
            {"component": "all", "kind": "interaction", "points": 1.82},
        ],
        "sum_of_terms": 14.76, "reconciles": True,
        "query": "scratch/acme/investigate/s/q03.py", "query_text": "import csv\n...",
        "rows_in": 5475, "rows_out": 3000,
    }
    d.update(kw)
    return d


def movement(**kw):
    # Acme's Supplier B cause, by hand: contribution 124,540.03 -> 170,661.70 while net
    # revenue 631,425.85 -> 689,795.85; the margin moves 19.72 -> 24.74, +5.02 pts.
    m = {"numerator_from": 124540.03, "numerator_to": 170661.70, "numerator_delta": 46121.67,
         "denominator_from": 631425.85, "denominator_to": 689795.85, "denominator_delta": 58370.00,
         "from": 19.72, "to": 24.74, "delta": 5.02, "unit": "pts of contribution margin",
         "period": "Q1 FY26 (Jan-Mar 2026, inclusive)",
         "query": "scratch/acme/investigate/s/q06_movement.py", "query_text": "import csv\n...",
         "query_output": ("contribution 124,540.03 -> 170,661.70 (+46,121.67); "
                          "net revenue 631,425.85 -> 689,795.85 (+58,370.00); 19.72% -> 24.74% (+5.02 pts)"),
         "rows_in": 5475, "rows_out": 3}
    m.update(kw)
    return m


def good() -> dict:
    return {
        "client": "acme", "scope_question": "q", "baseline": "b",
        "investigations": {
            "return-rate-doubled": {
                "finding": "return-rate-doubled", "title": "Return rate doubled",
                "investigated_on": "2026-08-26",
                "reverified": [fig("return rate Q1 FY26", 19.1, recorded=19.1, rederived=19.1, match=True)],
                "claim": "Supplier B's own rate rise accounts for 9.93 of the 14.75 points; Supplier A's rise accounts for 3.04; interaction 1.82; mix -0.03.",
                "claim_strength": "established",
                "mechanism": "Sizing returns on Supplier B lines rose to 59.0% of lines while Supplier A moved to 15.8%.",
                "preregistered_in": "scratch/acme/investigate/s/hypotheses.json",
                "decompositions": [decomposition()],
                "counter_hypotheses": [
                    hyp("mix"), hyp("common-cause", "supported", size="3.04 points (Supplier A)"),
                    hyp("measurement"), hyp("named", "supported", size="9.93 points"),
                ],
                "allocation_dependence": "none - return_handling is recorded per line in orders_export.csv (returned, line_value) and cogs_by_sku.csv (unit_cost_2023); no shared cost is spread",
                "allocation_pairs": [],
                "evidence": [fig("Supplier B return rate Q2 FY26", 59.0), fig("Supplier A return rate Q2 FY26", 15.8)],
                "recoverable_at_most": fig("ceiling", 46121.67, unit="rupees", query="scratch/acme/investigate/s/q05.py"),
                "baseline_movement_at_most": movement(),
                "open_questions": [],
                "status": "investigated",
            }
        },
    }


def one(d):
    return d["investigations"]["return-rate-doubled"]


def pair(**kw):
    p = {"label": "return cost per order",
         "allocation_free": fig("free", 150.0, unit="rupees", query="scratch/acme/investigate/s/q04.py"),
         "allocated": fig("alloc", 438.6, unit="rupees", query="scratch/acme/investigate/s/q04.py", rule="writedown spread by unit cost"),
         "conclusion_changes": False}
    p.update(kw)
    return p


class ValidateInvestigationTests(unittest.TestCase):
    def test_good_record_passes(self):
        self.assertEqual(v.validate_investigation(good()), [])

    def test_empty_counter_hypotheses_fails(self):
        d = good()
        one(d)["counter_hypotheses"] = []
        self.assertTrue(any("empty" in e for e in v.validate_investigation(d)))

    def test_every_class_must_be_covered(self):
        d = good()
        one(d)["counter_hypotheses"] = [hyp("named", "supported", size="9.93 points")]
        errors = v.validate_investigation(d)
        for cls in ("mix", "common-cause", "measurement"):
            self.assertTrue(any(f"class {cls!r}" in e for e in errors), errors)

    def test_only_mix_may_be_not_applicable_and_only_for_a_non_rate(self):
        d = good()
        one(d)["counter_hypotheses"][2] = hyp("measurement", "not_applicable", needs="no booking change indicated")
        errors = v.validate_investigation(d)
        self.assertTrue(any("never not_applicable" in e for e in errors), errors)
        d = good()
        one(d)["counter_hypotheses"][0] = hyp("mix", "not_applicable", needs="the finding is a rate-card step")
        errors = v.validate_investigation(d)
        self.assertTrue(any("has a decomposition" in e for e in errors), errors)
        one(d)["decompositions"] = "n/a - the finding is a rate-card step, not a rate over a denominator"
        one(d)["claim"] = "The January rate-card steps account for the rise; Supplier B's rate reached 59.0%."
        one(d)["mechanism"] = "Each January the base rate steps up and the invoice follows."
        self.assertEqual(v.validate_investigation(d), [])

    def test_killed_if_needs_a_number(self):
        d = good()
        one(d)["counter_hypotheses"][0]["killed_if"] = "if the mix did not change much"
        self.assertTrue(any("killed_if has no figure" in e for e in v.validate_investigation(d)))

    def test_thresholds_are_derived_not_chosen(self):
        # Phase 7, Finding 4: two runs pre-registered cuts at 6,000 and 8,000 on the same
        # corpus and returned different verdicts; nothing pinned the threshold.
        d = good()
        del one(d)["counter_hypotheses"][0]["threshold_from"]
        errors = v.validate_investigation(d)
        self.assertTrue(any("no threshold_from" in e for e in errors), errors)

    def test_preregistration_path_required(self):
        d = good()
        one(d)["preregistered_in"] = ""
        self.assertTrue(any("preregistered_in" in e for e in v.validate_investigation(d)))

    def test_ruled_out_needs_a_query_and_a_result(self):
        d = good()
        one(d)["counter_hypotheses"][0]["query_text"] = ""
        self.assertTrue(any("query_text" in e for e in v.validate_investigation(d)))
        d = good()
        one(d)["counter_hypotheses"][0]["result"] = ""
        self.assertTrue(any("no result" in e for e in v.validate_investigation(d)))

    def test_soft_words_are_not_a_ruling_out(self):
        d = good()
        one(d)["counter_hypotheses"][0]["result"] = "unlikely to matter"
        self.assertTrue(any("soft word" in e for e in v.validate_investigation(d)))

    def test_established_claim_cannot_coexist_with_open_alternative(self):
        d = good()
        one(d)["counter_hypotheses"][2] = hyp("measurement", "not_ruled_out", needs="a refunds export by reason")
        errors = v.validate_investigation(d)
        self.assertTrue(any("not_ruled_out" in e and "established" in e for e in errors), errors)
        one(d)["claim_strength"] = "partial"
        self.assertEqual(v.validate_investigation(d), [])

    def test_supported_alternative_needs_a_size(self):
        d = good()
        one(d)["counter_hypotheses"][1]["size"] = ""
        self.assertTrue(any("no size" in e for e in v.validate_investigation(d)))

    def test_decomposition_must_sum_to_the_total(self):
        d = good()
        one(d)["decompositions"][0]["terms"][0]["points"] = 1.0  # Supplier A quietly shrunk
        errors = v.validate_investigation(d)
        self.assertTrue(any("not the whole denominator" in e for e in errors), errors)

    def test_decomposition_needs_mix_interaction_and_two_rate_terms(self):
        d = good()
        one(d)["decompositions"][0]["terms"] = [{"component": "Supplier B", "kind": "rate", "points": 14.75}]
        one(d)["decompositions"][0]["sum_of_terms"] = 14.75
        errors = v.validate_investigation(d)
        self.assertTrue(any("at least two" in e for e in errors), errors)
        self.assertTrue(any("no mix term" in e for e in errors), errors)
        self.assertTrue(any("no interaction term" in e for e in errors), errors)

    def test_every_field_a_candidate_names_gets_a_table(self):
        # The story is about suppliers; an alternative lives on category. The
        # supplier table alone does not test it.
        d = good()
        one(d)["counter_hypotheses"][1]["field"] = "category"
        errors = v.validate_investigation(d)
        self.assertTrue(any("no decomposition by it" in e and "'category'" in e for e in errors), errors)
        one(d)["decompositions"].append(decomposition(components_by="category", metric="apparel return rate by category"))
        self.assertEqual(v.validate_investigation(d), [])

    def test_mix_candidate_must_name_its_field(self):
        d = good()
        del one(d)["counter_hypotheses"][0]["field"]
        self.assertTrue(any("must name the field" in e for e in v.validate_investigation(d)))

    def test_decompositions_may_be_na_with_a_reason(self):
        d = good()
        one(d)["counter_hypotheses"][0] = hyp("mix", "not_applicable", needs="not a rate")
        one(d)["decompositions"] = "n/a - the finding is a rate-card step, not a rate over a denominator"
        one(d)["claim"] = "The January rate-card steps account for the rise."
        one(d)["mechanism"] = "Each January the base rate steps up and the invoice follows."
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["decompositions"] = "skipped"
        self.assertTrue(any("decompositions must be" in e for e in v.validate_investigation(d)))

    def test_allocation_dependence_must_be_stated_and_consistent(self):
        d = good()
        one(d)["allocation_dependence"] = "none"
        self.assertTrue(any("no evidence" in e for e in v.validate_investigation(d)))
        d = good()
        one(d)["allocation_dependence"] = ""
        self.assertTrue(any("allocation_dependence must be" in e for e in v.validate_investigation(d)))
        d = good()
        one(d)["allocation_dependence"] = "see allocation_pairs"
        self.assertTrue(any("which is empty" in e for e in v.validate_investigation(d)))
        one(d)["allocation_pairs"] = [pair()]
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["allocation_dependence"] = "none - all costs at line level"
        self.assertTrue(any("not empty" in e for e in v.validate_investigation(d)))

    def test_allocation_pair_halves_are_full_figures_with_a_rule(self):
        d = good()
        one(d)["allocation_dependence"] = "see allocation_pairs"
        one(d)["allocation_pairs"] = [pair()]
        one(d)["allocation_pairs"][0]["allocated"]["rule"] = ""
        self.assertTrue(any("no rule" in e for e in v.validate_investigation(d)))
        one(d)["allocation_pairs"][0]["allocated"]["rule"] = "by order share"
        del one(d)["allocation_pairs"][0]["allocation_free"]["query_text"]
        self.assertTrue(any("allocation_free" in e and "query_text" in e for e in v.validate_investigation(d)))

    def test_allocation_that_changes_the_conclusion_blocks_established(self):
        d = good()
        one(d)["allocation_dependence"] = "see allocation_pairs"
        one(d)["allocation_pairs"] = [pair(conclusion_changes=True)]
        self.assertTrue(any("allocation pair changes the conclusion" in e for e in v.validate_investigation(d)))

    def test_unreproduced_figure_fails(self):
        d = good()
        one(d)["reverified"][0]["match"] = False
        self.assertTrue(any("did not reproduce" in e for e in v.validate_investigation(d)))

    def test_blocked_entry_still_needs_its_rerun_query_and_a_mismatch(self):
        d = good()
        one(d)["status"] = "blocked"
        one(d)["counter_hypotheses"] = []
        errors = v.validate_investigation(d)
        self.assertTrue(any("blocked on what" in e for e in errors), errors)
        one(d)["reverified"][0]["match"] = False
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["reverified"][0]["query_text"] = ""
        self.assertTrue(any("empty query_text" in e for e in v.validate_investigation(d)))

    def test_recoverable_at_most_is_a_figure_or_a_reasoned_not_derivable(self):
        d = good()
        one(d)["recoverable_at_most"] = "roughly 4 points"
        self.assertTrue(any("recoverable_at_most must be" in e for e in v.validate_investigation(d)))
        one(d)["recoverable_at_most"] = "not derivable"
        self.assertTrue(any("no reason" in e for e in v.validate_investigation(d)))
        one(d)["recoverable_at_most"] = "not derivable - returns by value are not in the P&L; would need a refunds export"
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["recoverable_at_most"] = {"value": 4.1, "unit": "pts"}  # no query behind it
        self.assertTrue(any("recoverable_at_most: missing keys" in e for e in v.validate_investigation(d)))

    def test_numbers_in_the_claim_must_exist_in_the_record(self):
        d = good()
        one(d)["claim"] = "Supplier B accounts for 9.93 of the 14.75 points and the fix is worth 6.2 pts of margin."
        errors = v.validate_investigation(d)
        self.assertTrue(any("'6.2'" in e and "number from nowhere" in e for e in errors), errors)
        # Years and quarter labels are not figures.
        one(d)["claim"] = "Between Q3 FY24 and 2026, Supplier B accounts for 9.93 of the 14.75 points."
        self.assertEqual(v.validate_investigation(d), [])

    def test_numbers_in_the_mechanism_must_exist_in_the_record(self):
        d = good()
        one(d)["mechanism"] = "Returns cost 438.59 rupees each, from the ops interview."
        errors = v.validate_investigation(d)
        self.assertTrue(any("mechanism contains '438.59'" in e for e in errors), errors)

    def test_recoverable_at_most_must_be_a_currency(self):
        # Phase 6 fix 1: rupees over a frozen denominator is not a movement of the baseline.
        d = good()
        one(d)["recoverable_at_most"]["unit"] = "pts of net revenue"
        errors = v.validate_investigation(d)
        self.assertTrue(any("must be a currency" in e for e in errors), errors)
        one(d)["recoverable_at_most"]["unit"] = "₹ per quarter"
        self.assertEqual(v.validate_investigation(d), [])

    def test_movement_needs_both_terms_before_and_after(self):
        d = good()
        del one(d)["baseline_movement_at_most"]["denominator_to"]
        errors = v.validate_investigation(d)
        self.assertTrue(any("numerator and denominator before and after" in e for e in errors), errors)

    def test_movement_ratio_is_recomputed_not_copied(self):
        # A "movement" that is rupees ÷ the frozen denominator: 46,121.67 / 631,425.85 = 7.30.
        d = good()
        one(d)["baseline_movement_at_most"].update(to=27.02, delta=7.30)  # 170,661.70 / 689,795.85 is 24.74
        errors = v.validate_investigation(d)
        self.assertTrue(any("not scale × numerator ÷ denominator" in e for e in errors), errors)

    def test_unmoved_denominator_needs_a_reason(self):
        d = good()
        one(d)["baseline_movement_at_most"].update(
            denominator_to=631425.85, denominator_delta=0.0, to=27.03, delta=7.31,  # 170661.70 / 631425.85
            query_output="contribution 124,540.03 -> 170,661.70; net revenue 631,425.85 -> 631,425.85; 19.72% -> 27.03%")
        errors = v.validate_investigation(d)
        self.assertTrue(any("denominator_unchanged_because" in e for e in errors), errors)
        one(d)["baseline_movement_at_most"]["denominator_unchanged_because"] = "a courier saving moves cost, not revenue"
        self.assertEqual(v.validate_investigation(d), [])

    def test_movement_terms_must_appear_in_the_query_output(self):
        # Review finding: a term typed into the JSON, not printed by the query.
        d = good()
        one(d)["baseline_movement_at_most"]["query_output"] = "contribution 124,540.03 -> 170,661.70; 19.72% -> 24.74%"
        errors = v.validate_investigation(d)
        self.assertTrue(any("denominator_from" in e and "does not appear in query_output" in e for e in errors), errors)
        one(d)["baseline_movement_at_most"]["query_output"] = ""
        self.assertTrue(any("query_output is empty" in e for e in v.validate_investigation(d)))

    def test_points_of_the_baseline_are_banned_on_other_figures(self):
        # Review finding: the frozen-denominator figure recorded as evidence with a label.
        d = good()
        one(d)["evidence"].append(fig("frozen ceiling", 7.30, unit="pts of contribution margin"))
        errors = v.validate_investigation(d)
        self.assertTrue(any("claims points of the baseline" in e for e in errors), errors)
        one(d)["evidence"][-1]["unit"] = "pts of return rate"  # a decomposition term is fine
        self.assertEqual(v.validate_investigation(d), [])

    def test_two_causes_need_their_overlap_recorded(self):
        d = good()
        second = dict(one(d), finding="meta", title="Meta")
        d["investigations"]["meta"] = second
        errors = v.validate_investigation(d)
        self.assertTrue(any("no entry for" in e and "return-rate-doubled / meta" in e for e in errors), errors)
        d["overlaps"] = [{"a": "return-rate-doubled", "b": "meta", "shared_rows": 11, "shared_recoverable": 0,
                          "basis": "returns recover contribution on returned lines; meta recovers ad spend - different money",
                          "query": "scratch/acme/investigate/overlap.py", "query_text": "import csv\n...",
                          "rows_in": 5475, "rows_out": 11}]
        self.assertEqual(v.validate_investigation(d), [])
        d["overlaps"][0]["shared_rows"] = "none"
        self.assertTrue(any("shared_rows must be an integer" in e for e in v.validate_investigation(d)))

    def test_overlap_is_measured_in_rupees_not_rows(self):
        # Phase 7, Findings 21/29: shared_rows counts orders touched, the wrong test for
        # whether two rupee figures overlap; the gate figure is shared_recoverable.
        d = good()
        d["investigations"]["meta"] = dict(one(d), finding="meta", title="Meta")
        d["overlaps"] = [{"a": "return-rate-doubled", "b": "meta", "shared_rows": 11,
                          "basis": "different money",
                          "query": "scratch/acme/investigate/overlap.py", "query_text": "import csv\n...",
                          "rows_in": 5475, "rows_out": 11}]
        errors = v.validate_investigation(d)
        self.assertTrue(any("shared_recoverable must be the rupees" in e and "re-run /investigate" in e
                            for e in errors), errors)
        d["overlaps"][0]["shared_recoverable"] = 46014.76
        d["overlaps"][0]["basis"] = ""
        errors = v.validate_investigation(d)
        self.assertTrue(any("basis is empty" in e for e in errors), errors)
        d["overlaps"][0]["basis"] = "both causes claim the contribution on the same 52 returned lines"
        self.assertEqual(v.validate_investigation(d), [])

    def test_a_per_unit_baseline_movement_is_legal_at_scale_1(self):
        # Phase 9, R4 finding 1: a dollars-per-unit KPI had no legal movement because
        # the validator hard-coded x100. Meridian's artifact cause, in the new shape:
        # spend / units, from 22,385.39 to 9,237.32 $ per unit.
        d = good()
        m = movement(numerator_from=38637176.83, numerator_to=15943622.83, numerator_delta=-22693554.00,
                     denominator_from=1726.0, denominator_to=1726.0, denominator_delta=0.0,
                     to=9237.32, delta=-13148.07,
                     query_output=("spend 38,637,176.83 -> 15,943,622.83 (-22,693,554.00); "
                                   "units 1,726 -> 1,726; 22,385.39 -> 9,237.32 $ per unit"))
        m["from"] = 22385.39
        m["scale"] = 1
        m["unit"] = "$ per transformer unit"
        m["denominator_unchanged_because"] = "the fix removes lump-sum dollars from the numerator; the unit count is untouched"
        one(d)["baseline_movement_at_most"] = m
        self.assertEqual(v.validate_investigation(d), [])
        # pts on a non-percentage baseline is the old bug wearing the new key.
        m["unit"] = "pts of the baseline"
        errors = v.validate_investigation(d)
        self.assertTrue(any("unit claims points but scale is" in e for e in errors), errors)
        # And the scale actually binds: a from/to pair that is not scale x n/d fails.
        m["unit"] = "$ per transformer unit"
        m["from"] = 11848.82
        errors = v.validate_investigation(d)
        self.assertTrue(any("not scale × numerator ÷ denominator" in e for e in errors), errors)

    def test_prose_states_direction_in_words_and_the_magnitude_grounds(self):
        # The meridian record's own construction: "lowered the KPI by $4,729.38" against
        # a recorded -4729.38 - unsigned prose matches by magnitude, explicit signs bind.
        d = good()
        one(d)["evidence"].append(fig("mix effect per unit", -4729.38, unit="$ per unit"))
        one(d)["claim"] = ("Supplier B accounts for 9.93 of the 14.75 points, and the mix shift "
                           "lowered the KPI by $4,729.38 per unit.")
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["claim"] = ("Supplier B accounts for 9.93 of the 14.75 points, and the mix shift "
                           "raised the KPI by +$4,729.38 per unit.")
        errors = v.validate_investigation(d)
        self.assertTrue(any("4729.38" in e for e in errors), errors)

    def test_scale_is_exactly_100_or_1(self):
        # Tier-1 review of phase 10: any positive scale passed, making the multiplier a
        # laundering lever rather than a unit.
        d = good()
        m = one(d)["baseline_movement_at_most"]
        m["scale"] = 50
        errors = v.validate_investigation(d)
        self.assertTrue(any("must be exactly 100" in e for e in errors), errors)

    def test_printed_terms_match_on_boundaries_not_substrings(self):
        # Tier-1 review of phase 10: a denominator of 1,726 was "printed" by 41,726.50.
        self.assertFalse(v._printed(1726.0, "total 41,726.50 across"))
        self.assertFalse(v._printed(1.0, "row 817 of the export"))
        self.assertTrue(v._printed(1726.0, "units 1,726 -> 1,726"))
        self.assertTrue(v._printed(1.0, "scale 1 applied"))

    def test_a_sign_before_the_currency_mark_is_a_negative(self):
        # Phase 9 tier-1 review: "-$464.29" in a recorded string parsed positive.
        d = good()
        one(d)["evidence"].append(fig("per-order fall", -464.29, unit="$ per order"))
        one(d)["mechanism"] = ("Sizing returns on Supplier B lines rose to 59.0% of lines while Supplier A "
                               "moved to 15.8%, and the per-order effect is -$464.29.")
        self.assertEqual(v.validate_investigation(d), [])

    def test_movement_may_be_not_derivable_with_a_reason(self):
        d = good()
        one(d)["baseline_movement_at_most"] = "not derivable"
        self.assertTrue(any("no reason" in e for e in v.validate_investigation(d)))
        one(d)["baseline_movement_at_most"] = "not derivable - the corpus has no line values for the returned orders"
        self.assertEqual(v.validate_investigation(d), [])

    def test_hand_worked_example_passes(self):
        # The command file's worked example must satisfy the validator it describes.
        # Since phase 8 the example is an invented client (Finding 2: the original
        # worked Acme's own Supplier B answer in the runner's required reading).
        d = good()
        m = movement(numerator_from=84150.00, numerator_to=105450.00, numerator_delta=21300.00,
                     denominator_from=412500.00, denominator_to=442500.00, denominator_delta=30000.00,
                     to=23.83, delta=3.43,
                     query_output=("contribution 84,150.00 -> 105,450.00 (+21,300.00); "
                                   "net revenue 412,500.00 -> 442,500.00 (+30,000.00); "
                                   "20.40% -> 23.83% (+3.43 pts)"))
        m["from"] = 20.40
        one(d)["baseline_movement_at_most"] = m
        self.assertEqual(v.validate_investigation(d), [])
        self.assertAlmostEqual(100 * m["numerator_to"] / m["denominator_to"], 23.83, places=2)
        self.assertAlmostEqual(100 * m["numerator_from"] / m["denominator_from"], 20.40, places=2)

    def test_cli_detects_the_record_kind(self):
        self.assertIn("investigations", v.main.__code__.co_consts)


class RefusalIsTheWholeWorkOrderTests(unittest.TestCase):
    """Phase 7, Finding 7: a `continue` after the missing-keys error suppressed every
    remaining check on the entry, so a human who did exactly what the refusal said
    earned a second refusal naming a defect the first message could have carried."""

    def test_missing_keys_do_not_suppress_the_other_checks(self):
        # The cold run's own construction: baseline_movement_at_most absent, and the
        # ceiling's unit claiming points of the baseline in the same entry.
        d = good()
        del one(d)["baseline_movement_at_most"]
        one(d)["recoverable_at_most"]["unit"] = "pts of Q1 FY26 contribution margin"
        errors = v.validate_investigation(d)
        self.assertTrue(any("missing keys ['baseline_movement_at_most']" in e for e in errors), errors)
        self.assertTrue(any("must be a currency" in e for e in errors), errors)

    def test_missing_claim_strength_with_a_conclusion_changing_pair_does_not_crash(self):
        # Tier-1 review of phase 8 reproduced a KeyError here: one unguarded read
        # survived the Finding 7 rewrite.
        d = good()
        del one(d)["claim_strength"]
        one(d)["allocation_dependence"] = "see allocation_pairs"
        one(d)["allocation_pairs"] = [pair(conclusion_changes=True)]
        errors = v.validate_investigation(d)
        self.assertTrue(any("missing keys ['claim_strength']" in e for e in errors), errors)

    def test_missing_keys_report_once_not_in_cascade(self):
        # The guards must not convert one absent key into a spray of secondary errors.
        d = good()
        del one(d)["baseline_movement_at_most"]
        errors = v.validate_investigation(d)
        self.assertEqual(len(errors), 1, errors)

    def test_comma_grouped_claim_figure_is_read_whole(self):
        # Phase 7, Finding 25, on the claim scan: "46,121.67" used to match from
        # mid-number as "121.67" and be rejected as a number from nowhere.
        d = good()
        one(d)["claim"] = ("Supplier B accounts for 9.93 of the 14.75 points; "
                           "contribution moved 46,121.67 in the quarter.")
        self.assertEqual(v.validate_investigation(d), [])
        one(d)["claim"] = ("Supplier B accounts for 9.93 of the 14.75 points; "
                           "contribution moved 99,999.99 in the quarter.")
        errors = v.validate_investigation(d)
        self.assertTrue(any("'99999.99'" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
