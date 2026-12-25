#!/usr/bin/env python3
"""Check and count the documented-failure tables. Standard library only.

Run from anywhere:  python3 tools/check_documented_failures.py
Exit 0 if every check holds, 1 if any fails. It checks the tables against
each other. It cannot tell whether a row is true: that is in the reports.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "matrices"
FAMILIES = ("capacitors", "power_components", "resistors", "diodes", "transistors",
            "inductors", "connectors", "sensors", "electromechanical", "integrated_circuits", "storage",
            "software", "robotics", "security_DRAFT", "loops_DRAFT")
EXTRA = {"software": ["damage_reached"], "security_DRAFT": ["damage_reached"],
         "robotics": ["robot_state"],
         "loops_DRAFT": ["sense", "compare", "act", "delay", "also_in_loop", "any_part_failed"]}
TAIL = ["evidence_as_received", "conditions", "conditions_source"]
KINDS = {"load", "heat", "water", "age", "install", "input", "make", "upkeep", "dirt",
         "radiation", "guard"}
COLUMNS = ["case_id", "subtype", "failure_mode", "event_summary", "source", "report_id",
           "year", "country", "evidence", "report_phrase", "url"]
INDEX_LABELS = ("CAUSE", "FAILED HERE", "FAILURE FOUND", "ALLEGED", "CONTEXT", "HAZARD", "STUDY",
                "DEFECT ONLY", "CLEARED")
EVIDENCE = set(INDEX_LABELS)
STATUS = {"CONFIRMED", "CORRECTED", "PARTLY", "COPY ONLY", "NOT REACHED"}
PART_STATE = {"FAILED FIRST", "HURT BY SOMETHING ELSE", "HEALTHY, FED A BAD INPUT",
              "HEALTHY, WRONG PLACE", "WRONG PART", "NOT THE PART", "NOT THERE",
              "NO FAILURE", "UNDETERMINED", "VOID"}


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def bare(report_id):
    """A report number without its two-digit revision: 10-002-01 is 10-002."""
    return report_id[:-3] if report_id[-3:-2] == "-" and report_id[-2:].isdigit() and report_id.count("-") > 1 else report_id


def tally(values):
    counts = Counter(values)
    return " · ".join(f"{k} {counts[k]}" for k in sorted(counts, key=lambda k: (-counts[k], k)))


def named(conditions):
    """Which of four a conditions cell is: named, NOT TIED, VOID or NOT READ."""
    if conditions in ("VOID", "NOT READ"):
        return conditions
    return "NOT TIED" if conditions.startswith("NOT TIED: ") else "named"


def condition_problems(row, status):
    """The conditions rule: no CAUSE on a part unless the report says what led to it."""
    text, evidence = (row.get("conditions") or "").strip(), row["evidence"]
    if not text:
        return ["empty conditions"]
    kind, found = named(text), []
    if evidence == "CAUSE" and kind != "named":
        found.append(f"CAUSE with conditions {kind}")
    if evidence == "FAILED HERE" and kind == "named":
        found.append("FAILED HERE although a condition is named")
    if kind == "NOT READ" and status != "NOT REACHED":
        found.append("NOT READ, but the report was reached")
    if kind == "VOID" and status == "NOT REACHED":
        found.append("VOID, but nobody read the report: NOT READ")
    if kind in ("named", "NOT TIED") and text.removeprefix("NOT TIED: ").split(":")[0] not in KINDS:
        found.append("conditions do not start with a known kind")
    return found


def main():
    problems = []
    tables = {f: read(ROOT / f"documented_failures_{f}.csv") for f in FAMILIES}
    checks = {r["case_id"]: r for r in read(ROOT / "documented_failures_checks.csv")}
    autopsy = {r["case_id"]: r for r in read(ROOT / "documented_failures_autopsy.csv")}
    moved = read(ROOT / "documented_failures_moved_out.csv")
    rows = [r for f in FAMILIES for r in tables[f]]
    ids = [r["case_id"] for r in rows]
    extra = {r["case_id"]: EXTRA.get(f, []) for f in FAMILIES for r in tables[f]}

    for case, count in Counter(ids + [r["case_id"] for r in moved]).items():
        if count > 1:
            problems.append(f"{case}: id used {count} times")
    for r in rows:
        case = r["case_id"]
        if list(r) != COLUMNS + extra[case] + TAIL:
            problems.append(f"{case}: columns differ")
        problems += [f"{case}: empty {c}" for c in r if not (r[c] or "").strip()]
        if r["evidence"] not in EVIDENCE:
            problems.append(f"{case}: unknown evidence label {r['evidence']!r}")
        if case not in checks or case not in autopsy:
            problems.append(f"{case}: no check row or no autopsy row")
            continue
        problems += [f"{case}: {p}" for p in condition_problems(r, checks[case]["status"])]
        if checks[case]["status"] not in STATUS:
            problems.append(f"{case}: unknown status {checks[case]['status']!r}")
        if autopsy[case]["part_state"] not in PART_STATE:
            problems.append(f"{case}: unknown part_state {autopsy[case]['part_state']!r}")
        problems += [f"{case}: empty autopsy {k}" for k, v in autopsy[case].items() if not v]
        if checks[case]["status"] == "NOT REACHED" and autopsy[case]["part_state"] != "VOID":
            problems.append(f"{case}: report not reached but part_state is filled")
    problems += [f"{c}: check or autopsy row without a table row"
                 for c in (set(checks) | set(autopsy)) - set(ids)]

    by_id = {r["case_id"]: r for r in rows}
    pairs = set()
    for case, r in checks.items():
        other = r["same_report"]
        if other:
            pairs.add(tuple(sorted((case, other))))
            if checks.get(other, {}).get("same_report") != case:
                problems.append(f"{case}: same_report {other} does not point back")
            elif bare(by_id[case]["report_id"]) != bare(by_id[other]["report_id"]):
                problems.append(f"{case}: same_report {other} has another report number")

    for r in moved:
        if r["now_at"] != "no table" and r["now_at"] not in by_id:
            problems.append(f"{r['case_id']}: now_at {r['now_at']} is not in a table")

    for f in FAMILIES:
        note = (ROOT / "documentation" / f"documented_failures_{f}.md").read_text(encoding="utf-8")
        for name, values in (("evidence", [r["evidence"] for r in tables[f]]),
                             ("conditions", [named(r["conditions"]) for r in tables[f]]),
                             ("source", [r["source"] for r in tables[f]]),
                             ("group", [checks[r["case_id"]]["group"] for r in tables[f] if r["case_id"] in checks]),
                             ("check", [checks[r["case_id"]]["status"] for r in tables[f] if r["case_id"] in checks])):
            if f"By {name}: {tally(values)}." not in note:
                problems.append(f"{f} note: the {name} totals differ from the table")

    index = (ROOT / "documentation" / "documented_failures_INDEX.md").read_text(encoding="utf-8")
    for f in FAMILIES + ("**total**",):
        part = rows if f == "**total**" else tables[f]
        counts = Counter(r["evidence"] for r in part)
        lost = sum(checks.get(r["case_id"], {}).get("status") == "NOT REACHED" for r in part)
        line = " | ".join([f"| {f}", str(len(part))] + [str(counts[e]) for e in INDEX_LABELS] + [f"{lost} |"])
        if line not in index:
            problems.append(f"index: the line for {f} differs from the table")

    print(f"{len(rows)} rows, {len(rows) - len(pairs)} separate reports, "
          f"{len(moved)} moved out")
    for f in FAMILIES:
        print(f"  {f}: {len(tables[f])}")
    print("evidence:  ", tally(r["evidence"] for r in rows))
    print("conditions:", tally(named(r["conditions"]) for r in rows))
    cause = [r for r in rows if r["evidence_as_received"] == "CAUSE"]
    print("CAUSE as received:", len(cause), "->", tally(
        r["evidence"] + (f" ({named(r['conditions'])})" if r["evidence"] == "FAILED HERE" else "")
        for r in cause))
    print("check:     ", tally(r["status"] for r in checks.values()))
    print("part_state:", tally(r["part_state"] for r in autopsy.values()))
    for p in problems:
        print("PROBLEM", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
