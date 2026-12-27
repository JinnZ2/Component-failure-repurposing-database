"""Run: python3 -I tools/test_check_failure_shapes.py . Standard library only."""
import csv
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cfs", HERE / "check_failure_shapes.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
GOOD = dict(zip(c.FIELDS, ["Two bars, one pin", "material", "One bar cracked", "The load moved", "Inside the joint", "Load the rest", "https://example.org", "OBSERVED"]))


def found(**change):
    return c.problems([{**GOOD, **{k.replace("_", " "): v for k, v in change.items()}}], c.FIELDS)


class Checker(unittest.TestCase):
    def test_table_in_the_repo_passes(self):
        with open(HERE.parent / "matrices/failure_shapes.csv", newline="", encoding="utf-8") as fh:
            rd = csv.DictReader(fh)
            rows = list(rd)
        self.assertEqual(c.problems(rows, rd.fieldnames), [])

    def test_empty_table_and_wrong_header_stop(self):
        self.assertTrue(c.problems([], c.FIELDS))
        self.assertTrue(c.problems([GOOD], c.FIELDS[:-1]))

    def test_status_is_a_whole_tag(self):
        for bad in ("OBSERVEDLY", "observed", "NOT OBSERVED", "SEEN"):
            self.assertTrue(found(Status=bad), bad)
        for ok in ("OBSERVED", "OBSERVED (secondary source)", "OBSERVED; no hardware tested", "OWED"):
            self.assertEqual(found(Status=ok), [], ok)

    def test_a_missing_source_in_any_spelling_stops(self):
        for bad in ("VOID", "void", " Void. ", "n/a", "None", "unknown", "TBD", "-"):
            self.assertTrue(found(Source=bad), bad)
        self.assertEqual(found(Source="void", Status="PROPOSED"), [])

    def test_loads_drawings_and_dates_pass(self):
        for ok in ("Load >= 5 N", "Load <= 12.5 kN", "See drawing 2.3.4", "Fig. 1.2.3 shows it", "Seen on 24.12.1967", "A 3.3 V supply",
                   "Pressure <= 5 bar", ">= 100 cycles", "Springs back to the /home/ mark", "Ran from 12:30:45"):
            self.assertEqual(found(Check=ok), [], ok)

    def test_private_text_still_stops(self):
        for bad in ("OpenSSL 1.0.1 was there", "v2.3.4 fails", "pkg>=1.2.3", "pkg==5", "CVE-2020-1234", "host 10.0.0.1", "host fe80::1", "host 2001:db8:0:1:1:1:1:1", "in /etc/passwd"):
            self.assertTrue(found(Happened=bad), bad)

    def test_plain_software_words_get_a_look_and_pass(self):
        for w in ("The formatter dropped the last paragraph", "The scheduler skipped the next task", "A query field took a second command",
                  "The signing key was printed in the log", "The package mirror went away", "A heap write went past its end"):
            self.assertEqual(found(Happened=w), [])
            self.assertTrue(c.looks([{**GOOD, "Happened": w}]), w)

    def test_an_observed_row_says_what_happened(self):
        self.assertTrue(found(Happened="VOID"))
        self.assertEqual(found(Happened="VOID", Status="OWED"), [])
        self.assertEqual(found(Relation="VOID"), [])

    def test_a_source_nobody_can_find_gets_a_look(self):
        self.assertTrue(c.looks([{**GOOD, "Source": "internal postmortem"}]))
        self.assertEqual(c.looks([GOOD]), [])

    def test_known_hole_software_with_no_software_word(self):
        self.assertEqual(c.looks([{**GOOD, "Happened": "The second step never ran"}]), [])


if __name__ == "__main__":
    unittest.main()
