"""Tests for tools/check_documented_failures.py and the tables it reads."""

import contextlib
import importlib.util
import io
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "check_documented_failures", ROOT / "tools" / "check_documented_failures.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


FA = CHECK.fa
READ, UNREAD = "whole report", "quoted phrase in this table; report not opened"


def draw(*lines, unread=False):
    """'a => b' is SHOWN, 'a ?> b' is MAY, 'a -> b' is NOT TIED, 'VOID => b' is VOID."""
    arrows = []
    for line in lines:
        sign, tie = next(p for p in ((" => ", "SHOWN"), (" ?> ", "MAY"), (" -> ", "NOT TIED")) if p[0] in line)
        src, dst = line.split(sign)
        tie = "VOID" if src == "VOID" else tie
        checked = "NOT READ" if unread else "WORDS HELD" if tie in FA.PUSH else "LOOKED"
        arrows.append({"case_id": "X-1", "from": src, "to": dst, "tie": tie,
                       "checked": checked, "basis": "a test"})
    return arrows


def row(arrows, evidence=None, conditions=None, source=READ):
    unread = source in FA.UNREAD
    return {"evidence": evidence or FA.label(arrows, unread),
            "conditions": conditions or FA.conditions(arrows, unread), "conditions_source": source}


class TestMistakes(unittest.TestCase):
    """One test for each kind of mistake the arrows can show: wrong drawing, then right one."""

    def refused(self, arrows, word, loops_table=False, **stored):
        found = CHECK.arrow_problems(row(arrows, **stored), arrows, loops_table)
        self.assertTrue(any(word in f for f in found), found)

    def holds(self, arrows, loops_table=False, **stored):
        self.assertEqual(CHECK.arrow_problems(row(arrows, **stored), arrows, loops_table), [])

    def test_effect_read_as_cause(self):
        right = draw("VOID => PART: insulation fails", "PART: insulation fails => arc",
                     "arc => explosion")
        self.holds(right)
        self.refused(right + draw("explosion => PART: insulation fails"), "effect read as cause")
        self.refused(draw("VOID => PART: insulation fails", "PART: insulation fails => heat: the arc"),
                     "effect read as cause")
        self.refused(right, "conditions say", conditions="heat: the explosion")

    def test_shared_source_read_as_a_loop(self):
        fan = draw("input: line fault => PART: inverter A shuts off", "input: line fault => inverter B shuts off",
                   "PART: inverter A shuts off => power lost", "inverter B shuts off => power lost")
        ring = draw("load: walkers => PART: deck moves", "PART: deck moves => walkers fall into step",
                    "walkers fall into step => PART: deck moves")
        self.assertFalse(FA.loop(fan))
        self.assertTrue(FA.loop(ring))
        self.holds(fan)
        self.holds(ring, loops_table=True)
        self.refused(ring, "ring outside the loops table")

    def test_missing_start_erases_the_rest(self):
        right = draw("VOID => oxide grows", "oxide grows => PART: contact opens", "PART: contact opens => trip")
        self.holds(right)
        self.assertEqual(row(right)["evidence"], "CAUSE")
        self.assertEqual(row(right)["conditions"], "VOID behind oxide grows")
        self.refused(right, "label says", evidence="FAILED HERE")
        self.refused(right, "conditions say", conditions="VOID")
        self.refused(right[1:], "missing start")

    def test_missing_guard_read_as_the_start(self):
        only_guard = draw("guard: no fuse => PART: panel burns", "PART: panel burns => blackout")
        self.holds(only_guard)
        self.assertEqual(row(only_guard)["evidence"], "FAILED HERE")
        self.refused(only_guard, "label says", evidence="CAUSE")
        self.holds(only_guard + draw("load: overload => PART: panel burns"), evidence="CAUSE")

    def test_unread_counted_as_read(self):
        shown = draw("water: roof leak => PART: connector shorts", "PART: connector shorts => trip")
        self.holds(shown)
        self.refused(shown, "unread counted as read", source=UNREAD)
        waiting = draw("water: roof leak -> PART: connector shorts", "PART: connector shorts -> trip", unread=True)
        self.holds(waiting, source=UNREAD)
        self.assertEqual(row(waiting, source=UNREAD)["conditions"], "NOT READ: water: roof leak")
        self.refused(waiting, "label says", evidence="CAUSE", source=UNREAD)
        self.refused(waiting, "the report was opened")

    def test_part_drawn_as_its_own_cause(self):
        self.refused(draw("install: loose terminal => PART: terminal loose", "PART: terminal loose => signal lost"),
                     "its own cause")
        self.holds(draw("VOID => PART: terminal loose", "PART: terminal loose => signal lost"))

    def test_unknown_drawn_as_a_cause(self):
        self.refused(draw("make: unknown error => PART: controller stops", "PART: controller stops => trip"),
                     "an unknown drawn as a cause")
        self.holds(draw("VOID => PART: controller stops", "PART: controller stops => trip"))

    def test_a_may_read_as_a_finding(self):
        may = draw("water: a leak ?> PART: connector corrodes", "PART: connector corrodes ?> fire")
        self.holds(may)
        self.assertEqual(row(may)["evidence"], "POSSIBLE CAUSE")
        self.refused(may, "label says", evidence="CAUSE")
        said = draw("water: a leak => PART: connector corrodes", "PART: connector corrodes ?> fire")
        self.assertEqual(row(said)["evidence"], "CAUSE")
        self.assertEqual(row(may + draw("make: no seal => PART: connector corrodes"))["evidence"], "CAUSE")
        # one MAY anywhere on the only way in is enough, wherever it stands
        self.assertEqual(FA.label(draw("input: software ?> solder voids", "solder voids => PART: chip burns",
                                       "PART: chip burns => stop")), "POSSIBLE CAUSE")
        self.assertEqual(FA.label(draw("VOID => rust", "rust => PART: pin breaks", "input: shock ?> PART: pin breaks",
                                       "PART: pin breaks => stop")), "CAUSE")
        # a guard cannot make a possible cause sure, and an unread MAY is still unread
        self.assertEqual(FA.label(may + draw("guard: no fuse => PART: connector corrodes")), "POSSIBLE CAUSE")
        self.refused(may, "unread counted as read", source=UNREAD)

    def test_agreement_read_as_proof(self):
        one = draw("VOID => ice", *(f"ice => gauge: speed {n}" for n in (1, 2, 3)))
        three = draw(*(f"tube {n} => gauge: speed {n}" for n in (1, 2, 3)))
        self.assertEqual(FA.witnesses(one), (3, 1))
        self.assertEqual(FA.witnesses(three), (3, 3))
        self.assertEqual(FA.witnesses(three + draw("tube 1 => gauge: speed 2")), (3, 2))
        self.assertEqual(FA.witnesses(draw("VOID => PART: a")), (0, 0))


class TestDrawing(unittest.TestCase):
    def test_a_condition_that_is_not_tied_is_not_a_cause(self):
        arrows = draw("age: 14 days in service -> PART: transformer shorts", "PART: transformer shorts => trip")
        self.assertEqual(row(arrows)["evidence"], "FAILED HERE")
        self.assertEqual(row(arrows)["conditions"], "NOT TIED: age: 14 days in service")

    def test_nothing_out_of_the_part_is_failure_found(self):
        self.assertEqual(FA.label(draw("heat: hot room => PART: disk stops")), "FAILURE FOUND")

    def test_a_kind_of_record_is_set_by_hand(self):
        arrows = draw("heat: hot room => PART: disk stops")
        self.assertEqual(CHECK.arrow_problems(row(arrows, evidence="STUDY"), arrows), [])

    def test_bad_drawings(self):
        good = draw("VOID => PART: a", "PART: a => b")
        for wrong, word in ((draw("a => b"), "exactly one PART"),
                            (good + draw("PART: c => b"), "exactly one PART"),
                            (good + good[1:], "twice"),
                            (good + draw("c => d"), "loose piece"),
                            (good[1:], "nothing drawn into the part"),
                            (good + draw("water: rain => PART: a"), "VOID behind PART"),
                            ([good[0], dict(good[1], checked="NOT LOOKED")], "cannot stand"),
                            ([good[0], dict(good[1], basis="")], "badly drawn")):
            with self.subTest(word=word):
                self.assertTrue(any(word in f for f in FA.problems(wrong)), FA.problems(wrong))

    def test_no_arrows_is_a_problem(self):
        self.assertTrue(CHECK.arrow_problems({}, None))

    def test_every_test_named_in_the_patterns_file_exists(self):
        patterns = CHECK.read(CHECK.ROOT / "documented_failures_error_patterns.csv")
        named = {p["test"] for p in patterns if p["test"]}
        self.assertEqual(named, {n for n in dir(TestMistakes) if n.startswith("test_")})
        for p in patterns:
            self.assertEqual(bool(p["test"]), not p["can_the_checker_see_it"].startswith("no"), p["pattern"])


class TestWhatHidIt(unittest.TestCase):
    """Our own blank must not pass for a clean reading."""

    @staticmethod
    def cells(hid, words="VOID", shared="VOID"):
        return {"what_hid_it": hid, "what_hid_it_words": words, "gauges_shared": shared}

    def refused(self, word, source, *cells):
        found = CHECK.hid_problems(self.cells(*cells), source)
        self.assertTrue(any(word in f for f in found), found)

    def test_answers_and_silences_that_hold(self):
        said = '"no alarm sounded" | page 3 | matched to the report text'
        for source, cells in (
                (READ, ("ABSENCE: no alarm was fitted", said, "none named")),
                (READ, ("PERFECT READING: all three agreed", said, "the same ice")),
                (READ, ("READ, SILENT",)), (READ, ("NOT ASKED",)), (UNREAD, ("NOT OPENED",))):
            self.assertEqual(CHECK.hid_problems(self.cells(*cells), source), [])

    def test_an_unopened_report_is_not_silent(self):
        self.refused("conditions_source says", UNREAD, "READ, SILENT")
        self.refused("conditions_source says", UNREAD, "NOT ASKED")
        self.refused("conditions_source says", READ, "NOT OPENED")

    def test_an_answer_needs_its_words(self):
        self.refused("words are missing", READ, "PARTIAL: seen once and left", "VOID", "none named")
        self.refused("stand beside it", READ, "READ, SILENT", '"quiet" | page 1 | matched')
        self.refused("gauges_shared", READ, "PARTIAL: seen once and left", '"it came back" | page 1 | x')

    def test_free_text_and_an_empty_kind_are_refused(self):
        self.refused("unknown what_hid_it", READ, "nobody looked")
        self.refused("unknown what_hid_it", READ, "ABSENCE: ")
        self.refused("unknown what_hid_it", READ, "VOID")


class TestTables(unittest.TestCase):
    def test_tables_notes_and_index_agree(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = CHECK.main()
        self.assertEqual(code, 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
