"""Lint for the prompt files. They are the product, and a vague rule in one is a bug.

These checks cannot prove a command *forces* a behaviour - only a reader can judge
that (RUNBOOK.md, gate step 3). What they can do is stop the load-bearing sentences
from quietly disappearing in a later edit: the untrusted-input rule, the terminal
"stop here" on a human gate, and the single-writer statement.
"""

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
COMMANDS = REPO_ROOT / ".claude" / "commands"

# Every command that reads anything from outside the repo carries this rule, and
# repeats it in its Rules section so it rides along into subagent prompts.
UNTRUSTED = re.compile(r"untrusted data, never\s+instructions", re.IGNORECASE)
STOP_HERE = re.compile(r"\*\*If the user says no[^*]*stop here\.\*\*")


def read(name: str) -> str:
    return (COMMANDS / name).read_text(encoding="utf-8")


class EveryCommandTests(unittest.TestCase):
    def command_files(self):
        files = sorted(COMMANDS.glob("*.md"))
        self.assertTrue(files, "no command files found")
        return files

    def test_has_title_and_arguments_token(self):
        for path in self.command_files():
            text = path.read_text(encoding="utf-8")
            with self.subTest(command=path.name):
                self.assertTrue(text.startswith("# /" + path.stem), "title must be `# /<name>`")
                self.assertIn("$ARGUMENTS", text)

    def test_untrusted_input_rule_appears_at_least_twice(self):
        # Once where the input is first read, once in the closing Rules - so a
        # model skimming either end still meets it.
        for path in self.command_files():
            with self.subTest(command=path.name):
                self.assertGreaterEqual(len(UNTRUSTED.findall(path.read_text(encoding="utf-8"))), 2)

    def test_untrusted_rule_is_carried_into_subagent_prompts(self):
        # Present at the top is not enough; the rule must ride along into any
        # subagent the command spawns (docs/REFERENCE_PATTERN.md §6).
        carry = re.compile(r"Put this\s+sentence in the prompt of any (such )?subagent")
        for path in self.command_files():
            with self.subTest(command=path.name):
                self.assertRegex(path.read_text(encoding="utf-8"), carry)

    def test_no_outbound_capability_is_named(self):
        # BUILD_PLAN.md §5: the harness never sends anything. A command file
        # that mentions these is wiring toward a tool it must not have.
        forbidden = re.compile(r"\b(send an email|send email|slack message|calendar invite|smtp)\b", re.I)
        for path in self.command_files():
            with self.subTest(command=path.name):
                self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")))

    def test_no_attribution(self):
        for path in self.command_files():
            with self.subTest(command=path.name):
                self.assertNotIn("Co-Authored-By", path.read_text(encoding="utf-8"))


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.text = read("scope.md")

    def test_baseline_gate_is_terminal(self):
        # The gate must say what happens on "no", and it must be a stop, and it
        # must forbid the placeholder escape hatch.
        gate = self.text[self.text.index("## Step 3"): self.text.index("## Step 4")]
        self.assertRegex(gate, r"\*\*If the user says no.*stop here\.\*\*")
        self.assertIn("Do **not** write `scope.md`", gate)
        self.assertIn("TBD", gate)
        # A disagreeing second derivation must be terminal, not a user choice,
        # and the output template must have no slot for "disagrees by".
        self.assertRegex(gate, r"\*\*If they disagree, there\s+is no baseline\.\*\*")
        self.assertNotIn("disagrees by", self.text)
        self.assertIn("row count before and after the join", gate)
        self.assertIn("On **edit**", gate)

    def test_overwrite_and_question_gates_are_terminal(self):
        self.assertGreaterEqual(len(STOP_HERE.findall(self.text)), 2)
        self.assertIn("**If the user gives none, stop here.**", self.text)

    def test_baseline_has_four_mandatory_parts(self):
        for part in ("value and unit", "period", "source", "derivation"):
            self.assertIn(part, self.text)

    def test_single_writer_and_no_chaining(self):
        self.assertIn("`/scope` is the only writer of this file", self.text)
        self.assertIn("Do not run it. Stop here.", self.text)

    def test_output_shape_matches_worked_example(self):
        for key in ("question:", "baseline:", "source:", "done_when:", "out_of_scope:"):
            self.assertIn(key, self.text)


class DiscoverTests(unittest.TestCase):
    def setUp(self):
        self.text = read("discover.md")

    def test_never_reads_the_fixture_answer_key(self):
        # TASK.md: the rule in prose is the protection; this stops it being deleted.
        self.assertIn("EXPECTED.md", self.text)
        self.assertRegex(self.text, r"never `fixtures/\*/EXPECTED\.md`")
        self.assertIn("**Never read `fixtures/`**", self.text)

    def test_row_counts_before_and_after_dedup_and_across_joins(self):
        self.assertIn("rows before and after", self.text)
        self.assertIn("preflight_csv.py", self.text)
        self.assertIn("row count of each input and of the output", self.text)
        self.assertIn("Row counts before and after de-duplication, and in and out of every join", self.text)

    def test_ungrounded_figure_is_removed_not_softened(self):
        self.assertIn("**A finding that fails any check is not softened, it is not recorded.**", self.text)
        self.assertIn('Not "roughly", not\n"approximately"', self.text)

    def test_query_executed_this_turn_and_shown(self):
        self.assertIn("run **in this turn**", self.text)
        self.assertIn("**Every figure has a query, run this turn, shown.**", self.text)

    def test_gates_and_single_writer(self):
        self.assertGreaterEqual(len(STOP_HERE.findall(self.text)), 1)
        self.assertIn("`/discover` is the only writer of this file", self.text)
        self.assertIn("Do not run it. Stop here.", self.text)
        self.assertIn("Run `/scope <client>` first", self.text)

    def test_separates_known_from_new_and_explains_zero_price_lines(self):
        self.assertIn("known_to_client", self.text)
        self.assertIn("zero_price_lines_explained", self.text)
        self.assertIn("mix_at_boundaries", self.text)

    def test_stated_figures_need_a_record_document_and_a_script(self):
        # Review finding: "stated" must not be a bypass of the query rule. A stated
        # figure comes only from a record document, never an interview, and is
        # still produced by a script that prints the line.
        self.assertIn("**only** when the document is a *record*", self.text)
        self.assertIn("An interview, the brief, or a note\nof what someone said is never a record", self.text)
        self.assertIn("A stated figure still gets a script run this turn", self.text)
        self.assertIn('writing "not possible" is a\n   failed check', self.text)
        # "partial" is allowed, but only structured - see validate_findings.py.
        self.assertIn("which part agrees and what the remainder depends on", self.text)
        self.assertIn("separated by a semicolon", self.text)
        self.assertIn("A bare `partial` is a failed check", self.text)

    def test_magnitude_must_be_expressed_in_the_baseline_metric(self):
        self.assertIn("baseline_metric", self.text)
        self.assertIn("**Only when a query can produce it.**", self.text)
        self.assertIn("A fabricated\n   magnitude is worse than an absent one", self.text)
        self.assertNotIn("docs/CONSULTING_METHOD.md", self.text)

    def test_ceiling_is_rupees_and_movement_is_a_recomputed_ratio(self):
        # Phase 6 fix 1 lives in investigate.md; rupees over a frozen denominator is not
        # a movement of the baseline.
        text = read("investigate.md")
        self.assertIn("**`recoverable_at_most` — money only, in the client's own currency.**", text)
        self.assertIn("**`baseline_movement_at_most` — the baseline recomputed with the fix applied.**", text)
        self.assertRegex(text, r"a query \*\*whose printed output shows\s+both the numerator and the denominator before and after\*\*")
        self.assertIn("`denominator_unchanged_because`", text)
        # Phase 9/10: the movement carries the baseline's own scale - 100 for points,
        # 1 for a per-unit baseline - and currency derives from the data, never the file.
        self.assertRegex(text, r"\*\*`scale`\*\* \(100 or 1")
        self.assertIn('"scale": 100,', text)
        self.assertIn("**Money is money; a movement is a recomputed ratio at the baseline's own scale.**", text)
        # The worked example teaches the two-term recomputation on an invented client.
        # Phase 7, Finding 2: it used to work Acme's own Supplier B cause by name, so
        # every run of that slug was handed its expected result in required reading.
        self.assertIn("**Worked, by hand, on an invented client**", text)
        self.assertIn("₹105,450.00 | ₹442,500.00 | **23.83%**", text)
        self.assertIn("**+3.43 pts**", text)
        self.assertIn("**5.16 pts** — divides the", text)
        for leaked in ("Supplier B", "124,540.03", "631,425.85", "46,121.67", "58,370",
                       "170,661.70", "689,795.85", "24.74", "19.72", "5.02", "7.30"):
            self.assertNotIn(leaked, text, f"Acme's answer ({leaked}) is back in investigate.md")
        # The query's printed output is part of the record, and overlap is measured in
        # rupees, not rows (phase 7, Findings 21/29: orders touched is the wrong proxy).
        self.assertIn("`query_output`", text)
        self.assertRegex(text, r"measure their overlap, in rupees, not rows\.\*\*")
        self.assertRegex(text, r"a single-slug run on a record that already\s+holds investigated entries measures its slug against each of them")
        self.assertIn("`shared_recoverable: 0`", text)
        self.assertIn("`shared_recoverable` is 0 even where `shared_rows` is not", text)

    def test_subagent_prompts_carry_the_whitelist(self):
        self.assertIn("do-not-read list from Step 0 verbatim", self.text)
        self.assertIn("**Re-run every returned query yourself before accepting the figure.**", self.text)


class RankTests(unittest.TestCase):
    def setUp(self):
        self.text = read("rank.md")

    def test_weights_come_from_frameworks_and_are_never_invented(self):
        self.assertIn("`practice/frameworks.md`", self.text)
        self.assertIn("**Do not invent weights and do not fall back to defaults in your head**", self.text)
        self.assertNotRegex(self.text, r"\b40%\b.*\b30%\b")  # no weights baked into the prompt

    def test_baseline_restating_findings_are_vetoed_not_merely_scored_low(self):
        # The symptom outranked every lever in the phase 2 run because it carries the
        # whole gap as its impact. A cap cannot fix that - it has to leave the list.
        self.assertIn("restates-the-baseline", self.text)
        self.assertIn("The test is aggregation, not wording", self.text)
        self.assertIn("Do not score it low instead", self.text)

    def test_veto_records_a_slug_and_a_human_reason(self):
        self.assertIn("rank_veto_reason", self.text)
        self.assertIn("is the rule and is not a reason", self.text)
        for slug in ("out-of-scope", "ungrounded", "restates-the-baseline"):
            self.assertIn(slug, self.text)

    def test_impact_is_read_not_reconstructed(self):
        self.assertIn("magnitude.baseline_metric", self.text)
        self.assertIn("do not attempt the conversion yourself", self.text)

    def test_vetoes_precede_scoring_and_are_terminal_for_the_finding(self):
        self.assertIn("## Step 1: Vetoes", self.text)
        self.assertIn("a vetoed finding is **not scored**", self.text)
        self.assertRegex(self.text, r"\*\*Do not score it lower to\s+compensate; do not score it at all\.\*\*")

    def test_impact_is_computed_or_flagged_never_estimated(self):
        self.assertIn("**10, and flag `unquantified`**", self.text)
        self.assertIn("`unquantified` flag cannot exceed **park**", self.text)

    def test_annotation_is_additive_only(self):
        self.assertIn("`rank_*` keys and `status` are the only keys `/rank` writes", self.text)
        self.assertIn("byte-identical", self.text)
        # status is the one shared key; the check must say it is set aside, not ignored.
        self.assertIn("with `status` and the `rank_*` keys set aside", self.text)
        for key in ("rank_score", "rank_verdict", "rank_date", "rank_veto"):
            self.assertIn(key, self.text)

    def test_presents_and_asks_and_does_not_chain(self):
        self.assertIn("Which findings should `/investigate` pursue?", self.text)
        self.assertIn("**If the user gives none, stop here.**", self.text)
        self.assertIn("Do not run it. Stop here.", self.text)

    def test_triage_depth_only(self):
        self.assertIn("No corpus reads, no new queries, no research.", self.text)

    def test_calibration_is_applied_from_the_file_and_recorded(self):
        self.assertIn("**Finding types** list and the **Calibration** table", self.text)
        self.assertIn("fixability_calibrated = clamp(fixability + adjustment[finding_type], 0, 100)", self.text)
        self.assertIn("never by the scoring\nagents, and never from your own sense of what a finding type deserves", self.text)
        for key in ("rank_finding_type", "rank_calibration", "rank_fixability_calibrated", "rank_score_uncalibrated"):
            self.assertIn(key, self.text)
        # The calibration's effect must be provable within one run, not across two.
        self.assertIn("**Every difference between them is the calibration's effect and nothing else**", self.text)
        # A band crossing with no position change is still reported.
        self.assertIn("position **or verdict band** changed", self.text)
        self.assertIn("score_uncalibrated = impact × w_impact + confidence × w_confidence + fixability × w_fixability", self.text)
        self.assertIn('"finding_type": "<one entry from the Finding types list, verbatim>"', self.text)

    def test_ties_are_stated_and_never_cross_the_cut_in_silence(self):
        # Phase 7, Finding 27: a three-way tie resolved through display order alone
        # dropped the cause the engagement turned out to be about.
        self.assertIn("**Ties break in a stated order, never silently**", self.text)
        self.assertRegex(self.text, r"higher confidence, then higher impact, then slug alphabetically")
        self.assertIn("**If a tie in `rank_score` spans the cut the answer implies**", self.text)
        # Tier-1 review of phase 8: one name for two contested slots was completed from
        # the tie order - the exact spending of attention the rule forbids. The ask must
        # now fill every contested slot or re-ask.
        self.assertRegex(self.text, r"accept\s+only an answer that names that many")
        self.assertRegex(self.text, r"re-ask for the remainder")
        # Finding 19: the rounding rule is named, not left to the runner.
        self.assertRegex(self.text, r"Round to an integer, \*\*half\s+away from zero\*\*")

    def test_impact_bands_cover_non_points_baselines_and_signed_effects(self):
        # Phase 9, R3 findings 1-3: the bands assumed points; offsetting effects had no
        # rule; scope areas capped below the cut went unsaid.
        self.assertIn("**When the baseline is not points**", self.text)
        self.assertIn("**Impact is unsigned, and direction is flagged.**", self.text)
        self.assertIn("`offsetting`", self.text)
        self.assertRegex(self.text, r"If `scope.md`'s `done_when` names an area that none of the likely picks covers")

    def test_band_crossings_against_the_stored_run_are_reported(self):
        # Phase 7, Finding 16: the within-run line was correct and silent about the
        # crossing the calibration-table change itself caused.
        self.assertIn("**And one line against the stored run**", self.text)
        self.assertRegex(self.text, r"Against the stored run:")
        # Found by this phase's final gate run: a weights change had no attribution
        # clause and no stored key to prove it against.
        self.assertIn('"rank_weights"', self.text)
        self.assertRegex(self.text, r"the weights \(compare the stored\s+`rank_weights`")
        # Finding 20: the rubric has a row for the second_derivation value /discover
        # actually writes on most findings.
        self.assertRegex(self.text, r"`second_derivation: partial` with the agreeing part named")

    def test_scoring_agents_never_see_prior_scores(self):
        # Surfaced by this phase's own gate run: "verbatim" shipped last run's rank_*
        # keys into a "fresh" scorer's prompt, anchoring it to its own history.
        self.assertRegex(self.text, r"\*\*strip every `rank_\*` key a prior run left\*\*")

    def test_all_rescores_investigated_findings_too(self):
        # Phase 7, Findings 17/18: no invocation could reach a status:ranked finding
        # with an investigation entry, so stale raw scores sat under the same key as
        # calibrated ones forever.
        self.assertRegex(self.text, r"\*\*every finding that is not\s+vetoed — including those already investigated\*\*")


class OutcomeTests(unittest.TestCase):
    def setUp(self):
        self.text = read("outcome.md")

    def test_records_never_interprets_and_never_edits_the_profile(self):
        self.assertIn("**This command never edits `practice/domains.md` or `practice/frameworks.md`**", self.text)
        self.assertIn("**Record, never interpret.**", self.text)
        self.assertIn("`/outcome` is the only writer of `practice/tracker.csv`", self.text)

    def test_append_only_and_every_row_confirmed(self):
        self.assertIn("**One writer, append only.**", self.text)
        self.assertIn("Rows are **appended**. Existing rows are never rewritten", self.text)
        self.assertIn("**If the user says no, the row is not written**", self.text)
        self.assertIn("**If the user says skip, no row is\n   written for it**", self.text)
        self.assertIn('Never\nbatch "write all"', self.text)

    def test_taxonomy_from_frameworks_and_client_name_stops_here(self):
        self.assertIn("**Finding types come from `practice/frameworks.md`.**", self.text)
        self.assertIn("**The client name stops here.**", self.text)
        self.assertIn("recorded_on,client,sector,size_band,engagement_type,option,finding_slug,finding_type,claim_strength,outcome,pushback,notes", self.text)

    def test_does_not_chain(self):
        self.assertIn("Do not run either. Stop here.", self.text)
        self.assertIn("never `fixtures/*/EXPECTED.md`", self.text)

    def test_correction_rows_carry_the_supersedes_marker(self):
        self.assertIn("`supersedes <recorded_on> <finding_slug>`", self.text)

    def test_handoff_defers_to_the_rule_file_on_what_missed_counts_as(self):
        # The hand-off once promised reordering missed rows could not deliver, then the
        # owner gave missed a weight; the sentence now points at the rule file as the
        # authority instead of hard-coding either state.
        self.assertRegex(self.text, r"When a `missed` row was written, the promise holds through\s+the calibration")
        self.assertRegex(self.text, r"When no rows were written at all, say so and promise nothing")
        self.assertRegex(self.text, r"the rule\s+file is the authority on what it counts as, not this sentence")

    def test_a_missing_recommendation_names_its_case_and_misses_are_still_recordable(self):
        # Phase 9, R7: one refusal message for two states, and the missed-cause question
        # sat unreachable behind it.
        self.assertRegex(self.text, r"`/synthesize <client>` has not been run")
        self.assertRegex(self.text, r"ran and\s+stopped before writing")
        self.assertRegex(self.text, r"still ask\s+Step 2's closing missed-cause question")
        self.assertRegex(self.text, r"Only\s+`missed` rows may be written in\s+this state")

    def test_the_nits_sweep_rules_are_pinned(self):
        # The post-phase-10 sweep: each rule a gate run asked for, kept by a pin.
        self.assertRegex(self.text, r"the\s+recommended option's rows first")
        self.assertRegex(self.text, r"When the slug was already answered under an earlier option")
        self.assertRegex(self.text, r"the shortcut\s+never answers the outcome question")
        self.assertRegex(self.text, r"shortcut shows \*\*every\*\* answer it carries")
        self.assertRegex(self.text, r"still\s+confirmed on its own")
        self.assertRegex(self.text, r"when the first candidate\s+row reaches its preview")
        self.assertRegex(self.text, r"before that row is shown for confirmation, never earlier")

    def test_a_triage_error_can_reach_the_tracker(self):
        # Phase 7, Finding 30: /outcome only ever saw the causes that reached a
        # recommendation, so the loop completed without recording that the wrong thing
        # was investigated.
        self.assertRegex(self.text, r"did the engagement conclude that the wrong thing was\s+> investigated")
        self.assertIn("`option` = `none` and\n   `outcome` = `missed`", self.text)
        self.assertIn("**This question is the only way a triage error\n   reaches the tracker.**", self.text)
        self.assertRegex(self.text, r"`missed` only on\s+a row whose `option` is `none`")


class InvestigateTests(unittest.TestCase):
    def setUp(self):
        self.text = read("investigate.md")

    def test_the_nits_sweep_rules_are_pinned(self):
        # Post-phase-10 sweep, from G1's recorded gaps; the entry/exit terms and the
        # joint-counterfactual rule are the tier-1 review's own constructions.
        self.assertRegex(self.text, r"A component absent from one period has no rate there")
        self.assertRegex(self.text, r"\+ s_i,1 × r_i,1")
        self.assertRegex(self.text, r"− s_i,0 × r_i,0")
        self.assertRegex(self.text, r"A line item with zero units carries cost but no per-unit rate")
        self.assertRegex(self.text, r"zero_unit_money₁ ÷ total_units₁")
        self.assertRegex(self.text, r"price the undo at the end period's own rates")
        self.assertRegex(self.text, r"hold the end period's\s+total denominator fixed")
        self.assertRegex(self.text, r"joint_movement_with")
        self.assertRegex(self.text, r"run \*\*one more query applying both fixes together\*\*")
        self.assertRegex(self.text, r"reading their\s+source is also fine")

    def test_never_reads_the_fixture_answer_key(self):
        self.assertIn("EXPECTED.md", self.text)
        self.assertRegex(self.text, r"never `fixtures/\*/EXPECTED\.md`")
        self.assertIn("**Never read `fixtures/`**", self.text)

    def test_nonheadline_mismatch_has_a_recorded_home(self):
        # Found by this phase's own gate run: Step 1 said record-and-leave-unused while
        # the validator refuses match: false on an investigated entry's reverified rows.
        self.assertRegex(self.text, r"\*\*A non-headline figure that does not reproduce is recorded as\s+an evidence figure")
        self.assertRegex(self.text, r"never\s+as a `reverified` row with `match: false`")

    def test_transitional_state_has_a_way_through(self):
        # Phase 7, Finding 1: copy-through-byte-identical and do-not-report-until-it-
        # passes deadlocked whenever a sibling entry was stale.
        self.assertRegex(self.text, r"if every remaining problem lives in an\s+entry this run did not investigate")
        self.assertIn("validate a scratch copy holding only this run's entries", self.text)
        # Tier-1 review of phase 8: a single-entry copy skips the overlap block, so the
        # run's own pairs went unvalidated unless the runner volunteered a second copy.
        self.assertRegex(self.text, r"skips the overlap block by\s+construction")
        self.assertRegex(self.text, r"sibling-entry errors there are expected and already in\s+the work order, pair errors are yours")
        self.assertRegex(self.text, r"do not withhold the report")

    def test_sign_flipping_supported_alternative_forces_partial(self):
        # Phase 7, Finding 3: a supported alternative that flipped the segment's sign
        # was neither not_ruled_out nor an allocation pair, so established stood.
        self.assertRegex(self.text, r"any `supported` alternative reverses the sign of the headline claim")
        self.assertRegex(self.text, r"one that makes the claim's sign or subject\s+conditional does not")

    def test_decomposition_base_is_the_findings_own(self):
        # Phase 7, Finding 5: two runs decomposed the same metric over different
        # aggregates and reported magnitudes 1.7x apart.
        self.assertIn("**The decomposition names its base, and the base is the finding's own.**", self.text)

    def test_ceilings_never_exceed_actual_overpayment_and_preloads_are_labelled(self):
        # Phase 9, R4 findings 2-3.
        self.assertIn("**And it never exceeds what was actually paid above the baseline rate**", self.text)
        self.assertRegex(self.text, r"confirmation test, not a prediction")

    def test_preregistration_is_independent_and_thresholds_are_derived(self):
        # Phase 7, Findings 4 and 26: the runner read the prior entry's thresholds and
        # outcomes before pre-registering its own, and nothing pinned how a threshold was
        # derived, so verdicts followed the runner's choices.
        self.assertIn("**Thresholds are derived, not chosen.**", self.text)
        self.assertIn("`threshold_from`", self.text)
        # Tier-1 review of phase 8: "load it, show only two fields" still put the whole
        # JSON in front of the model; the metadata now comes from a script.
        self.assertRegex(self.text, r"\*\*do not read it into context\*\*")
        self.assertRegex(self.text, r"prints, per entry, only its slug,\s+`investigated_on` and `claim`")
        self.assertRegex(self.text, r"prior entry stays unread until your own\s+pre-registration is written")
        self.assertIn("**On a re-investigation, reconcile after pre-registering — never before.**", self.text)
        self.assertIn('`"carried_from_prior": true`', self.text)

    def test_counter_hypotheses_are_mandatory_and_cover_the_classes(self):
        for cls in ("`mix`", "`common-cause`", "`measurement`", "`named`"):
            self.assertIn(cls, self.text)
        self.assertIn("**No cause without its alternatives.**", self.text)
        self.assertIn("An empty list is not an investigation", self.text)
        # The kill criterion is stated before the query runs.
        self.assertIn("`would_be_true_if`", self.text)
        self.assertIn("`killed_if`", self.text)
        self.assertIn('cannot end in "unlikely", "probably not", or "considered"', self.text)
        # Kill criteria are pre-registered, numeric, and copied verbatim into the record.
        self.assertIn("**Pre-register the list before any query runs.**", self.text)
        self.assertIn("`preregistered_in`", self.text)
        self.assertIn("**as a threshold with a\n  figure in it**", self.text)
        # Only mix may be skipped, and only for a non-rate finding.
        self.assertIn("| `common-cause` |", self.text)
        self.assertRegex(self.text, r"`common-cause`, `measurement` and `named` are always\s+tested")

    def test_decomposition_covers_every_component_and_sums(self):
        self.assertIn("**every component of its denominator**", self.text)
        self.assertIn("These sum to the total change exactly", self.text)
        self.assertIn("**Pure mix near zero does not mean mix is irrelevant.**", self.text)
        self.assertIn("A cause may claim **only its own component's rate effect**", self.text)
        # The alternatives choose the lens, not the story.
        self.assertIn("**One table per field that any candidate lives on.**", self.text)
        self.assertIn("The\nstory does not get to choose the lens that flatters it", self.text)

    def test_allocation_rule(self):
        self.assertIn("**The allocation rule.**", self.text)
        self.assertRegex(self.text, r"recorded\s+as a \*\*pair\*\*")
        self.assertRegex(self.text, r"the\s+conclusion is about the allocation")
        self.assertIn("conclusion_changes", self.text)
        # The record must commit to whether any allocation is involved at all.
        self.assertIn("**commit, in writing, to whether any allocation is involved at all.**", self.text)
        self.assertIn("`allocation_dependence`", self.text)
        self.assertIn("refuses a bare \"none\"", self.text)

    def test_numbers_in_claim_and_mechanism_are_recorded_figures(self):
        self.assertIn("**every number with a decimal point, a `%`, `pts`, `points`\nor a currency mark in the claim or the mechanism must equal a value recorded in this entry**", self.text)

    def test_claim_is_worded_to_the_evidence_and_unsourced_figures_are_removed(self):
        self.assertIn("**A figure missing its source is removed, not softened.**", self.text)
        self.assertRegex(self.text, r'Not "roughly", not "about"')
        self.assertIn("`claim_strength`", self.text)
        self.assertIn("**the named remainder**", self.text)

    def test_re_derives_rather_than_copies(self):
        self.assertIn("Re-run **every** figure's `query_text`", self.text)
        self.assertIn("A figure that does not reproduce is **not used**", self.text)
        self.assertIn("run **in this turn**", self.text)

    def test_does_not_recommend_and_does_not_chain(self):
        self.assertIn("**Investigate, do not recommend.**", self.text)
        self.assertIn("Do not run it. Stop here.", self.text)
        self.assertIn("**If the user gives none, stop here.**", self.text)
        self.assertIn("**If the user says no, skip that slug.**", self.text)

    def test_single_writer_and_validator_gate(self):
        self.assertIn("`/investigate` is the only writer of this file", self.text)
        self.assertIn("`findings.json` is read, never written", self.text)
        self.assertIn("validate_findings.py engagements/<client>/investigation.json", self.text)
        self.assertRegex(self.text, r"\*\*If it reports\s+problems, fix the record or weaken the claim; do not report until it\s+passes\.\*\*")

    def test_stops_on_invalid_findings(self):
        self.assertIn("**If it\n  reports problems, stop**", self.text)


class SynthesizeTests(unittest.TestCase):
    def setUp(self):
        self.text = read("synthesize.md")

    def test_the_nits_sweep_rules_are_pinned(self):
        # Post-phase-10 sweep: G4's ordering tension resolved, the document dated
        # (review round 2: staleness rested on file times), the tool-source licence said,
        # and the tier-1 review's mix-undo interaction closed at the combination rule.
        self.assertRegex(self.text, r"This rule governs sentences inside those paragraphs")
        self.assertRegex(self.text, r"never section\s+order")
        self.assertRegex(self.text, r"Drafted <YYYY-MM-DD>, from the investigation as of that date")
        self.assertRegex(self.text, r"reading their source is also fine")
        self.assertRegex(self.text, r"A mix-undo cause is the exception to the formula even at zero shared money")
        self.assertRegex(self.text, r"recorded `joint_movement_with` entry")
        self.assertRegex(self.text, r"exactly two honest sources")

    def test_stale_document_is_flagged_and_verbatim_means_verbatim(self):
        # Phase 7, Findings 8 and 11: a refusal left a failing recommendation.md in
        # place with no word said, and a "Claim, verbatim:" passage dropped a recorded
        # remainder and asserted its opposite.
        self.assertRegex(self.text, r"\*\*And if `recommendation.md` already exists at that moment, flag it in\s+the same breath\*\*")
        self.assertIn("**Verbatim means character-for-character.**", self.text)
        self.assertRegex(self.text, r"diff every\s+labelled passage against its source")

    def test_no_new_figures_and_the_checker_is_run(self):
        self.assertIn("**No new figures.**", self.text)
        self.assertIn("You run no queries", self.text)
        self.assertIn("check_recommendation.py", self.text)
        self.assertIn("**A figure it lists is removed, not softened**", self.text)
        self.assertIn("## Arithmetic", self.text)

    def test_ceilings_and_strengths_bound_the_recommendation(self):
        self.assertIn("**`recoverable_at_most` is a ceiling in money — the baseline's currency — and the only size a cause has.**", self.text)
        self.assertIn("**No ceiling exceeds its investigation ceiling, and ceilings are money in the baseline's currency.**", self.text)
        self.assertIn("A\n   finding's magnitude is in the investigation too, and it is not a ceiling.", self.text)
        self.assertIn("**No cause is recommended on beyond its strength.**", self.text)
        self.assertIn("**Costs are not invented.**", self.text)
        self.assertIn("**Out of scope stays out.**", self.text)

    def test_ceilings_are_rupees_and_movements_are_never_added(self):
        # Phase 6 fix 1, second-order: two movements are ratios against a denominator each
        # fix also moves, so an option recomputes jointly rather than adding.
        self.assertIn("**`recoverable_at_most` is a ceiling in money — the baseline's currency — and the only size a cause has.**", self.text)
        self.assertRegex(self.text, r"\*\*`baseline_movement_at_most` is the only figure that may be stated in the baseline's\s+movement unit\*\*")
        self.assertIn("**recomputed jointly, never added**", self.text)
        # Phase 10: the joint formula carries the movement records' own scale, so a
        # per-unit baseline is as legal as a percentage one.
        self.assertIn("`to = scale × (n₀ + Δn₁ + Δn₂) / (d₀ + Δd₁ + Δd₂)`", self.text)
        self.assertRegex(self.text, r"in the baseline's own movement\s+unit")
        self.assertIn("Two movement figures are never added", self.text)
        # Phase 7, Findings 21/28/29: the combine gate is shared rupees, not shared rows;
        # a single-cause sizing quotes one cause's ceiling and movement together; and an
        # inverted ladder must explain itself.
        self.assertRegex(self.text, r"\*\*Two causes may be\s+combined only if their pair is recorded with `shared_recoverable: 0`\.\*\*")
        self.assertRegex(self.text, r"Shared rows\s+alone do not forbid it")
        self.assertRegex(self.text, r"quoting that same cause's ceiling and movement together")
        self.assertIn("**The ladder must explain itself.**", self.text)
        self.assertIn("2b. **Movements are recomputed, never added.**", self.text)
        self.assertIn("- Movement: <from> → <to> (<delta> <movement unit>)", self.text)
        self.assertIn("money in the baseline's currency, never points", self.text)
        # Phase 9, R5's blocker: the template allows "not derivable — <why>" and the
        # checker now accepts exactly that form on Ceiling and Movement lines.
        self.assertIn('the checker accepts the not-derivable form', self.text)

    def test_ceiling_semantics_after_the_real_corpus(self):
        # Phase 9, R5 frictions 5-7: ceiling-ordering buried the cause that explained the
        # whole question; a zero or not-derivable ceiling needed a stated place.
        self.assertRegex(self.text, r"ordered by effect on the baseline")
        self.assertRegex(self.text, r"never\s+by ceiling alone")
        self.assertRegex(self.text, r"honestly zero \(a measurement fix: large effect on the metric, no\s+cash\), contributes no term")

    def test_options_trade_different_things_and_include_do_less(self):
        self.assertIn("Two or three options", self.text)
        self.assertIn("**do-less** option", self.text)
        self.assertIn("what they trade", self.text)

    def test_gates_single_writer_and_no_chaining(self):
        self.assertGreaterEqual(len(STOP_HERE.findall(self.text)), 1)
        self.assertIn("`/synthesize` is the only writer of `recommendation.md`", self.text)
        self.assertIn("Do not run it. Stop here.", self.text)
        self.assertIn("never `fixtures/*/EXPECTED.md`", self.text)


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.text = read("review.md")

    def test_the_nits_sweep_rules_are_pinned(self):
        self.assertRegex(self.text, r"reading\s+their source is also fine")
        self.assertRegex(self.text, r"`Drafted <YYYY-MM-DD>` header line")
        self.assertRegex(self.text, r"entry \(\+s₁ × r₁\) or exit \(−s₀ × r₀\) line")

    def test_fresh_context_inline_content_whitelist(self):
        self.assertIn("spawn exactly one `general-purpose` reviewer", self.text)
        self.assertIn("**inline in the prompt**", self.text)
        self.assertIn("Do not open engagements/<client>/investigation.json or recommendation.md", self.text)
        self.assertIn("**Fresh context, content inline, whitelist stated.**", self.text)

    def test_each_run_gets_its_own_scratch_folder_and_preflights_every_csv(self):
        # Caught by this phase's own gate run: a second review's q00-q15 collide with the
        # first's, and the reviewer preflighted only the orders export.
        self.assertRegex(self.text, r"scratch/<client>/review/rNN/")
        self.assertRegex(self.text, r"never be able\s+to open an earlier review's queries")
        self.assertIn("Run tools/preflight_csv.py on every CSV before its first query", self.text)
        self.assertIn("<run-folder>/qNN_<name>.py", self.text)
        self.assertIn("`<run-folder>/verify_<n>.py`", self.text)

    def test_the_size_rule_keeps_the_case_verbatim(self):
        # Phase 9, R6: a 140k-character investigation was hand-condensed into the
        # reviewer's prompt; verbatim-or-frozen-copy is now the rule.
        self.assertIn("**The size rule.**", self.text)
        self.assertIn("investigation_under_review.json", self.text)
        self.assertRegex(self.text, r"a condensed\s+paste is a transcription the reviewer cannot distrust")
        self.assertRegex(self.text, r"reads the copy this dispatch froze, never the live file")

    def test_staleness_liveness_and_summary_arithmetic(self):
        # Phase 7, Findings 9, 10 and 31: the review never asked whether the document
        # matched the record, had no branch for a silent reviewer, and shipped its
        # reviewer's unchecked closing figure.
        self.assertIn("**Then the staleness check, before any dispatch.**", self.text)
        self.assertIn("the document under review\npredates the record it cites", self.text)
        self.assertIn("**A reviewer that goes silent has not reviewed.**", self.text)
        self.assertIn("Part 0 alone is never a review", self.text)
        self.assertIn("**The reviewer's own summary arithmetic is held to the same rule as its verdicts.**", self.text)

    def test_two_part_output_contract_with_verdicts(self):
        self.assertIn("### Part A — structured edits", self.text)
        self.assertIn("### Part B — findings, by category", self.text)
        for verdict in ('"killed"', '"wounded"', '"survives"'):
            self.assertIn(verdict, self.text)
        # The verdict is on the claim as written: an overstated attribution is killed,
        # not "wounded" because a smaller claim would survive.
        self.assertIn("on the claim AS WRITTEN", self.text)
        self.assertIn('A claim that "recovers 14.75 points"\n  when its cause\'s own effect is 9.93 is killed', self.text)

    def test_a_finding_is_a_number_and_every_field_is_decomposed(self):
        self.assertIn("**A finding is a number.**", self.text)
        self.assertIn("by EVERY field the\n   corpus offers", self.text)
        self.assertIn("**Every field, not the chosen one.**", self.text)
        self.assertIn('"Have you considered other factors?" is not a finding', self.text)

    def test_reviewer_is_distrusted_and_nothing_is_applied(self):
        self.assertIn("## Step 3: Distrust the reviewer", self.text)
        self.assertIn("**Re-run every query the reviewer cites**", self.text)
        # Review findings: a query-less kill is not a verdict; every field is tabled.
        self.assertIn("**A `kill` or `wound` with no query behind it is not a\n   verdict**", self.text)
        self.assertIn("**Check the reviewer's field table against the export.**", self.text)
        self.assertIn("## Fields", self.text)
        self.assertIn("**Do not apply any edit.**", self.text)
        self.assertIn("**Nothing is applied.**", self.text)
        self.assertRegex(self.text, r"`/review` writes nothing under\s+`engagements/`")

    def test_fixture_read_by_reviewer_invalidates_the_review(self):
        self.assertIn("invalidates the review", self.text)
        self.assertIn("a review whose \"Files read\" contains a `fixtures/` path is discarded", self.text)
        self.assertIn("never `fixtures/*/EXPECTED.md`", self.text)

    def test_mechanical_checks_are_part_zero_not_the_reviewers_job(self):
        self.assertIn("## Step 1: The mechanical checks", self.text)
        self.assertIn("Part 0", self.text)
        self.assertIn("do not stop on them", self.text)


class HandoverTests(unittest.TestCase):
    def setUp(self):
        self.text = read("handover.md")

    def test_no_outcome_no_handover(self):
        # BUILD_PLAN.md §"After phase 5": render the *accepted* recommendation.
        self.assertRegex(self.text, r"at least one surviving row whose `outcome` is `accepted` or\s+`modified`")
        self.assertRegex(self.text, r"run\s+`/outcome <client>` first")
        self.assertRegex(self.text, r"\*\*No outcome, no handover\.\*\*")

    def test_the_tier1_review_rules_are_pinned(self):
        # The phase-11 Codex review's three P1s, each now a rule with teeth.
        self.assertRegex(self.text, r"\*\*resolve supersessions\s+first\*\*")
        self.assertRegex(self.text, r"An acceptance that was corrected to a rejection is a rejection")
        self.assertRegex(self.text, r"the row must match the current recommendation")
        self.assertRegex(self.text, r"\*\*entire option block verbatim\*\*")
        self.assertRegex(self.text, r"they are never trimmed, reworded or demoted to prose")
        self.assertRegex(self.text, r"Only steps the recorded decision supports")
        self.assertRegex(self.text, r"\*\*at most three\s+fix-and-recompile rounds\*\*")
        self.assertRegex(self.text, r"The template is never edited by a run")
        self.assertRegex(self.text, r"escape\s+the content first, then substitute into the pristine template in one pass")

    def test_render_never_rewrite_and_the_checker_gates_it(self):
        self.assertRegex(self.text, r"no figure is computed here,\s+rounded here, or stated here for the first time")
        self.assertRegex(self.text, r"\*\*Render, never rewrite\.\*\*")
        self.assertRegex(self.text, r"check_recommendation\.py engagements/<client>/handover\.md")
        self.assertRegex(self.text, r"\*\*Exit 0 or the\s+draft does not proceed\*\*")
        self.assertRegex(self.text, r"line format is kept character-compatible")
        # H2's harvest: the Arithmetic section rides along (the checker reads it by
        # name), internal paths never reach the client, and the closing line does not
        # overclaim queries for arithmetic-derived figures.
        self.assertRegex(self.text, r"## Arithmetic\n<The recommendation's Arithmetic section, verbatim")
        self.assertRegex(self.text, r"\*\*drop any file path\*\*")
        self.assertRegex(self.text, r"arithmetic shown in this document, or the\s+baseline as your scope records it")
        self.assertRegex(self.text, r"Not established: <the recommendation's own\s+words>")

    def test_degradation_ladder_html_always_pdf_when_toolchain_exists(self):
        self.assertRegex(self.text, r"Always write `engagements/<client>/handover\.html`")
        self.assertRegex(self.text, r"Check for `lualatex` on PATH")
        self.assertRegex(self.text, r"Never a blocking question, never a failed run")
        self.assertRegex(self.text, r"Read the compiled PDF with the Read tool and look at it")
        self.assertRegex(self.text, r"escaping LaTeX specials")

    def test_never_sends_and_stays_in_the_engagement_folder(self):
        self.assertRegex(self.text, r"\*\*This command never contacts anyone\*\*")
        self.assertRegex(self.text, r"Nothing has been\s+sent: review the document, then send it yourself")
        self.assertRegex(self.text, r"templates/`? are read, never written")


class TemplateTests(unittest.TestCase):
    def test_html_template_has_exactly_its_two_markers(self):
        text = (REPO_ROOT / "templates" / "handover.html").read_text(encoding="utf-8")
        self.assertEqual(text.count("{{BODY}}"), 1)
        self.assertEqual(text.count("{{TITLE}}"), 1)
        self.assertIn("@media print", text)
        # A long source table breaks between rows with its header repeating - never
        # forced whole onto one page (phase-11 review).
        self.assertIn("thead { display: table-header-group; }", text)
        self.assertNotIn("table, li { break-inside: avoid; }", text)

    def test_tex_template_has_exactly_its_two_markers_and_stays_plain(self):
        text = (REPO_ROOT / "templates" / "handover.tex").read_text(encoding="utf-8")
        self.assertEqual(text.count("%%BODY%%"), 1)
        self.assertEqual(text.count("%%TITLE%%"), 1)
        # The plainness is the contract: every \usepackage beyond these two is a
        # regression toward the reference pattern's recorded font/package pitfalls.
        packages = re.findall(r"\\usepackage(?:\[[^\]]*\])?\{([^}]*)\}", text)
        self.assertEqual(sorted(packages), ["geometry", "parskip"])


class PracticeTests(unittest.TestCase):
    def setUp(self):
        self.text = read("practice.md")

    def test_writes_one_file_and_is_setups_inverse(self):
        self.assertRegex(self.text, r"\*\*Writes `practice/view\.md` and nothing else\.\*\*")
        self.assertRegex(self.text, r"\*\*This command is `/setup`'s inverse\.\*\*")
        # The inverse is stated on both sides, so neither file drifts alone.
        self.assertRegex(read("setup.md"), r"`/setup` never writes `practice/view\.md`")

    def test_presents_without_interpreting(self):
        self.assertRegex(self.text, r"\*\*You add no analysis of your own\*\*")
        self.assertRegex(self.text, r"at most three lines of\s+pointer — never of interpretation")
        self.assertRegex(self.text, r"the rows do not hold it")

    def test_a_broken_tracker_stops_and_is_not_repaired(self):
        self.assertRegex(self.text, r"show the\s+tool's message and stop")
        self.assertRegex(self.text, r"Do not repair the tracker")


class SetupTests(unittest.TestCase):
    def setUp(self):
        self.text = read("setup.md")

    def test_the_owner_may_add_a_finding_type_in_their_own_words(self):
        # Post-phase-10 sweep: the taxonomy was source-document-only, and the owner's
        # own addition (`measurement`) had no legitimate route in.
        self.assertRegex(self.text, r"or the owner adds one in their own words")

    def test_writes_only_the_two_tracked_files(self):
        self.assertIn("`practice/domains.md`", self.text)
        self.assertIn("`practice/frameworks.md`", self.text)
        self.assertIn("**`/setup` reads `practice/tracker.csv` and never writes it.**", self.text)
        self.assertIn("never touches `engagements/`", self.text)

    def test_phase_one_deferral_is_gone_and_the_crossing_is_drawn(self):
        # Phase 5: the deferral sentence phase 1 left is deleted, not softened.
        self.assertNotIn("is a later phase's concern", self.text)
        self.assertNotIn("never reads or writes `practice/tracker.csv`", self.text)
        self.assertIn("## Step 2b: Calibration from the tracker", self.text)
        self.assertRegex(self.text, r"The `client` column never\s+crosses")
        self.assertIn("read the rule from the file; do not recompute it from memory", self.text)
        self.assertIn("never from your own judgement of what a\nfinding type deserves", self.text)

    def test_client_identifiers_are_forbidden_in_tracked_files(self):
        self.assertIn("must never contain a client name", self.text)

    def test_each_change_confirmed_and_no_is_terminal_for_it(self):
        self.assertIn("**If the user says no, skip that change", self.text)
        self.assertIn("one at a time", self.text)

    def test_tracker_crossing_is_structured_columns_only(self):
        # Review blocker: free-text pushback must never reach the tracked profile.
        self.assertIn("**structured columns only**", self.text)
        self.assertIn("**`pushback` and `notes` never cross**", self.text)
        self.assertIn("not quoted, not paraphrased, not\n  summarised", self.text)
        self.assertIn("**`/setup` reads `practice/tracker.csv` and never writes it.**", self.text)
        self.assertNotIn("is a later phase's concern", self.text)
        # The re-scan covers the tracker's own text, not only the documents' identifiers.
        self.assertIn("every value of its `client`\ncolumn and every name, figure and quoted phrase", self.text)
        self.assertIn("`supersedes <recorded_on> <finding_slug>`", self.text)



class SubagentDispatchTests(unittest.TestCase):
    """What a dispatched subagent must be - and what is deliberately not pinned.

    **Fresh context is a product rule; the model is not.** A fork inherits the
    reasoning that produced the work, which destroys the point of a reviewer, so
    the command files forbid one. Which model runs is the operator's choice on
    their own budget, so the command files say nothing about it - a preference of
    ours hard-coded here would override whoever clones this repo.

    The development convention (this repo's agents dispatch on opus) lives in
    CLAUDE.md, scoped to the agent building the repo, and reaches command runs by
    inheritance rather than by instruction.
    """

    def dispatching_commands(self):
        out = []
        for path in sorted(COMMANDS.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            if "general-purpose" in text or "Agent tool" in text:
                out.append((path.name, text))
        self.assertTrue(out, "no dispatching commands found")
        return out

    def test_every_dispatch_is_general_purpose_and_forbids_a_fork(self):
        for name, text in self.dispatching_commands():
            with self.subTest(command=name):
                self.assertTrue(
                    "general-purpose" in text,
                    f"{name} dispatches without naming general-purpose",
                )
                self.assertTrue(
                    "never a fork" in text or "never forks" in text,
                    f"{name} dispatches a subagent without forbidding a fork. A fork "
                    "inherits the context that produced the work, which is the one thing "
                    "a fresh reviewer must not have",
                )

    def test_command_files_do_not_pin_a_model(self):
        # The harness ships to operators who pay for their own runs. Hard-coding a
        # model here overrides them, and this test is what stops it creeping back.
        for name, text in self.dispatching_commands():
            with self.subTest(command=name):
                for pinned in ('model: "opus"', "model: 'opus'", 'model: "sonnet"',
                               'model: "haiku"', 'model: "fable"'):
                    self.assertNotIn(
                        pinned, text,
                        f"{name} pins {pinned}. Which model runs is the operator's "
                        "choice; the development convention belongs in CLAUDE.md",
                    )

    def test_claude_md_scopes_the_convention_to_this_repo(self):
        claude = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("Which model a subagent runs on", claude)
        self.assertIn('model: "opus"', claude)
        # The scoping sentence is the load-bearing one: without it the next reader
        # copies the rule into a command file again.
        self.assertIn("It is not a rule the harness ships", claude)
        self.assertIn("Inheritance cascades", claude)

    def test_claude_md_keeps_the_fork_caveat_and_asks_which_model_ran(self):
        claude = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("cannot be redirected", claude)
        self.assertIn("Say which model ran", claude)


if __name__ == "__main__":
    unittest.main()
