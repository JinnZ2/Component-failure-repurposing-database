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


def problems(evidence, conditions, status="CONFIRMED"):
    return CHECK.condition_problems({"evidence": evidence, "conditions": conditions}, status)


class TestConditionsRule(unittest.TestCase):
    def test_cause_needs_a_condition(self):
        for conditions in ("", None, "VOID", "NOT TIED: age: 14 days in service"):
            with self.subTest(conditions=conditions):
                self.assertTrue(problems("CAUSE", conditions))
        self.assertTrue(problems("CAUSE", "NOT READ", "NOT REACHED"))

    def test_cause_with_a_condition_holds(self):
        self.assertEqual(problems("CAUSE", "water: roof leak"), [])

    def test_failed_here_holds_without_one(self):
        self.assertEqual(problems("FAILED HERE", "VOID"), [])
        self.assertEqual(problems("FAILED HERE", "NOT READ", "NOT REACHED"), [])
        self.assertTrue(problems("FAILED HERE", "water: roof leak"))

    def test_void_and_not_read_stay_apart(self):
        self.assertTrue(problems("FAILURE FOUND", "VOID", "NOT REACHED"))
        self.assertTrue(problems("FAILURE FOUND", "NOT READ", "CONFIRMED"))

    def test_kind_is_known(self):
        self.assertTrue(problems("CAUSE", "bad luck"))


class TestTables(unittest.TestCase):
    def test_tables_notes_and_index_agree(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = CHECK.main()
        self.assertEqual(code, 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
