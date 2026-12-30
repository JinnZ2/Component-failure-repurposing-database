"""Run: python3 -I tools/test_check_study_leads.py   Standard library only."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("csl", HERE / "check_study_leads.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

SHA = "0123456789abcdef0123456789abcdef01234567"
LEAD = dict(zip(c.LEAD_FIELDS, [
    "SL-1a2b3c4d", "Some-repo", "docs/notes.md", "10-12", SHA,
    "a strut that clicks over", "it was simulated", "the lead died out at one damping",
    "the file's own result", "VOID",
    "damping 0.1 to 0.5, simulation only", "REFUTED_HERE", "VOID",
    "the warning itself, PROPOSED", "squeeze a springy strip and tap it",
    "one bench run with a matched control", "VOID", "VOID", "OBSERVED (read in the repo)"]))
FEAS = dict(zip(c.FEAS_FIELDS, [
    "FS-1a2b3c4d", "Some-repo", "README.md", "5-9", SHA,
    "water out of dry air", "drinking water where no dew forms", "salt soaks up vapour at night, sun drives it off",
    "humidity above 30 percent", "never built", "one weighed salt bed overnight",
    "drying a closed box without power", "weigh the bed before and after", "CALCULATION",
    "PROPOSED (feasibility sample, read in the repo)"]))
GAP = dict(zip(c.GAP_FIELDS, [
    "EG-1a2b3c4d", "Some-repo", "lattice/expansion.py", "226-226", SHA, "FROZEN_CONSTANT",
    "the fade is one fixed number", "return base_epsilon",
    "the note says the fade follows the bend", "DOCSTRING", "lattice/expansion.py", "223-223",
    "Higher curvature -> faster decay", "the docstring above it",
    "when a spiral pulls in tight, what happens to the energy there",
    "EXPLANATION GAP? (reading, not a scope edge)"]))


def found(table, fields, kind, **change):
    row = {**table, **{k.replace("_", " "): v for k, v in change.items()}}
    return c.problems([row], fields, fields, kind)


class Tables(unittest.TestCase):
    def test_the_three_tables_in_the_repo_pass(self):
        self.assertEqual(0, c.main(HERE.parent))

    def test_a_good_row_of_each_kind_passes(self):
        self.assertEqual([], c.problems([LEAD], c.LEAD_FIELDS, c.LEAD_FIELDS, "lead"))
        self.assertEqual([], c.problems([FEAS], c.FEAS_FIELDS, c.FEAS_FIELDS, "sample"))
        self.assertEqual([], c.problems([GAP], c.GAP_FIELDS, c.GAP_FIELDS, "gap"))

    def test_a_reordered_header_is_caught(self):
        self.assertEqual(1, len(c.problems([LEAD], list(reversed(c.LEAD_FIELDS)), c.LEAD_FIELDS, "lead")))


class Slots(unittest.TestCase):
    def test_an_empty_slot_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Still_missing=""))

    def test_a_slot_that_says_none_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Still_missing="none"))

    def test_void_is_how_an_empty_slot_reads(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Still_missing="VOID"))

    def test_todo_is_a_trace_kind_and_not_blank(self):
        self.assertEqual([], found(GAP, c.GAP_FIELDS, "gap", **{"Trace left by the earlier run": "TODO"}))


class Provenance(unittest.TestCase):
    def test_a_short_revision_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Commit="0123456"))

    def test_an_id_that_is_not_a_content_id_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Id="lead-3"))

    def test_a_status_with_no_tag_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Status="looked at it"))


class StopKinds(unittest.TestCase):
    def test_the_six_kinds_are_kept_apart(self):
        for kind in c.STOP_KINDS:
            self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", **{"Stop kind": kind}))
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", **{"Stop kind": "FAILED"}))

    def test_a_lead_with_no_conditions_says_failed_here(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Conditions="VOID"))
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Conditions="VOID", Status="FAILED HERE, cause VOID"))

    def test_failed_here_does_not_belong_on_a_row_that_has_conditions(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Status="FAILED HERE, cause VOID"))


class Gaps(unittest.TestCase):
    def test_a_gap_row_is_marked_as_a_reading(self):
        self.assertTrue(found(GAP, c.GAP_FIELDS, "gap", Status="OBSERVED"))

    def test_a_gap_row_carries_both_quotes(self):
        self.assertTrue(found(GAP, c.GAP_FIELDS, "gap", Quote="x"))
        self.assertTrue(found(GAP, c.GAP_FIELDS, "gap", **{"Trace quote": "x"}))

    def test_a_shape_outside_the_seven_is_caught(self):
        self.assertTrue(found(GAP, c.GAP_FIELDS, "gap", **{"Reads as": "SMALL"}))


class Cause(unittest.TestCase):
    """A cause may only stand where the conditions that led to it stand with it."""

    def test_a_cause_beside_failed_here_is_caught(self):
        out = found(LEAD, c.LEAD_FIELDS, "lead", Conditions="VOID",
                    Status="FAILED HERE, caused by the thin oxide")
        self.assertTrue(any("states a cause" in line for line in out), out)

    def test_a_cause_only_in_stopped_here_is_caught(self):
        out = found(LEAD, c.LEAD_FIELDS, "lead", Conditions="VOID",
                    **{"Stopped here": "the run ended because the seed drifted",
                       "Status": "FAILED HERE, cause VOID"})
        self.assertTrue(any("states a cause" in line for line in out), out)

    def test_blank_conditions_raise_the_failed_here_rule_too(self):
        out = found(LEAD, c.LEAD_FIELDS, "lead", Conditions="")
        self.assertTrue(any("FAILED HERE" in line for line in out), out)
        self.assertTrue(any("is empty" in line for line in out), out)

    def test_no_conditions_with_the_cause_void_passes(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Conditions="VOID",
                                   **{"Stopped here": "no run is recorded",
                                      "Status": "FAILED HERE, cause VOID"}))

    def test_a_cause_beside_recorded_conditions_passes(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead",
                                   **{"Stopped here": "it stopped because the damping was held at 0.1"}))


class SecondKind(unittest.TestCase):
    def test_a_second_kind_outside_the_six_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", **{"Second stop kind": "GAVE_UP"}))

    def test_a_second_kind_that_repeats_the_first_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", **{"Second stop kind": "REFUTED_HERE"}))

    def test_two_kinds_that_differ_pass(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", **{"Second stop kind": "UNMEASURED"}))


class StoppedHereIs(unittest.TestCase):
    def test_an_unknown_value_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", **{"Stopped here is": "probably right"}))

    def test_a_reading_with_no_exception_is_caught(self):
        out = found(LEAD, c.LEAD_FIELDS, "lead", **{"Stopped here is": "my reading of it"})
        self.assertTrue(any("Exception the file states" in line for line in out), out)

    def test_a_reading_with_the_exception_passes(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead",
                                   **{"Stopped here is": "my reading of it",
                                      "Exception the file states": "the file adds: holds at 19 of 20 seeds"}))


class Quotes(unittest.TestCase):
    def test_a_quote_cut_short_is_caught(self):
        out = found(GAP, c.GAP_FIELDS, "gap", **{"Trace quote": "Higher curvature -> faster decay..."})
        self.assertTrue(any("cut short" in line for line in out), out)

    def test_a_whole_quote_passes(self):
        self.assertEqual([], found(GAP, c.GAP_FIELDS, "gap",
                                   **{"Trace quote": "Higher curvature (tight spiral) -> faster decay"}))


class People(unittest.TestCase):
    def test_a_person_named_any_other_way_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Tried="measured by Dana on a bench"))

    def test_the_owner_and_the_handle_pass(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Tried="written by the owner"))
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Tried="run by JinnZ2"))

    def test_a_model_family_passes(self):
        self.assertEqual([], found(LEAD, c.LEAD_FIELDS, "lead", Tried="reported by Kimi"))


class Private(unittest.TestCase):
    def test_a_network_address_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Tried="the box at 192.168.1.4"))

    def test_a_home_path_is_caught(self):
        self.assertTrue(found(LEAD, c.LEAD_FIELDS, "lead", Tried="held in /home/user/notes"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
