#!/usr/bin/env python3
"""Check and count the documented-failure tables. Standard library only.

Run from anywhere:  python3 tools/check_documented_failures.py
Exit 0 if every check holds, 1 if any fails. The arrows are the record: the
label and the conditions of a row are worked out from them, and a stored one
that disagrees is a problem. Everything else is checked against each other.
OK does not mean a row is true: that is in the reports.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import failure_arrows as fa  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / "matrices"
FAMILIES = ("capacitors", "power_components", "resistors", "diodes", "transistors",
            "inductors", "connectors", "sensors", "electromechanical", "integrated_circuits", "storage",
            "software", "robotics", "security_DRAFT", "loops_DRAFT")
EXTRA = {"software": ["damage_reached"], "security_DRAFT": ["damage_reached"],
         "robotics": ["robot_state"],
         "loops_DRAFT": ["sense", "compare", "act", "delay", "also_in_loop", "any_part_failed"]}
TAIL = ["evidence_as_received", "conditions", "conditions_source"]
KINDS = set(fa.KINDS)
ANY_PART_FAILED = {"YES", "YES (software)", "NO", "VOID"}
COLUMNS = ["case_id", "subtype", "failure_mode", "event_summary", "source", "report_id",
           "year", "country", "evidence", "report_phrase", "url"]
INDEX_LABELS = ("CAUSE", "POSSIBLE CAUSE", "FAILED HERE", "FAILURE FOUND", "ALLEGED", "CONTEXT", "HAZARD", "STUDY",
                "DEFECT ONLY", "CLEARED")
EVIDENCE = set(INDEX_LABELS)
STATUS = {"CONFIRMED", "CORRECTED", "PARTLY", "COPY ONLY", "NOT REACHED"}
PART_STATE = {"FAILED FIRST", "HURT BY SOMETHING ELSE", "HEALTHY, FED A BAD INPUT",
              "HEALTHY, WRONG PLACE", "WRONG PART", "NOT THE PART", "NOT THERE",
              "NO FAILURE", "UNDETERMINED", "VOID"}

# What hid the failure. A blank of ours must not pass for a clean reading, so there are three kinds of nothing.
HID_KINDS = ("ABSENCE", "PARTIAL", "PERFECT READING")
HID_NOTHING = ("READ, SILENT", "NOT ASKED", "NOT OPENED")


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
    """Which kind a conditions cell is. A state with VOID behind it is not a condition."""
    if conditions in ("VOID", "NOT READ"):
        return conditions
    for mark in ("NOT TIED", "NOT READ"):
        if conditions.startswith(mark + ": "):
            return mark
    return "VOID behind a state" if conditions.startswith("VOID behind ") else "named"


def arrow_problems(row, arrows, loops_table=False):
    """The drawing itself, then the stored label and conditions against the drawing."""
    if not arrows:
        return ["no arrows"]
    unread = row["conditions_source"] in fa.UNREAD
    found = fa.problems(arrows, unread, loops_table)
    if fa.part(arrows) is None:
        return found
    worked, cell = fa.label(arrows, unread), fa.conditions(arrows, unread)
    if row["evidence"] not in fa.SET_BY_HAND and row["evidence"] != worked:
        found.append(f"label says {row['evidence']}, the arrows say {worked}")
    if row["conditions"] != cell:
        found.append(f"conditions say {row['conditions']!r}, the arrows say {cell!r}")
    return found


def hid(cell):
    """ABSENCE, PARTIAL, PERFECT READING, or which kind of nothing."""
    kind, colon, text = cell.partition(": ")
    if colon and kind in HID_KINDS and text.strip():
        return kind
    return cell if cell in HID_NOTHING else None


def hid_problems(row, conditions_source):
    """An answer needs its words. Silence needs a report that was opened."""
    found, kind = [], hid(row["what_hid_it"])
    words, shared = row["what_hid_it_words"], row["gauges_shared"]
    if kind is None:
        return [f"unknown what_hid_it {row['what_hid_it']!r}"]
    if (kind == "NOT OPENED") != (conditions_source in fa.UNREAD):
        found.append(f"what_hid_it says {kind}, conditions_source says {conditions_source}")
    if kind in HID_KINDS and words == "VOID":
        found.append("what_hid_it is answered and the report's words are missing")
    if kind in HID_NOTHING and (words != "VOID" or shared != "VOID"):
        found.append(f"what_hid_it says {kind} and words or a shared source stand beside it")
    if kind in HID_KINDS and shared == "VOID":
        found.append("gauges_shared must name the shared source or say none named")
    return found


def main():
    problems = []
    tables = {f: read(ROOT / f"documented_failures_{f}.csv") for f in FAMILIES}
    checks = {r["case_id"]: r for r in read(ROOT / "documented_failures_checks.csv")}
    autopsy = {r["case_id"]: r for r in read(ROOT / "documented_failures_autopsy.csv")}
    moved = read(ROOT / "documented_failures_moved_out.csv")
    arrows = fa.read(ROOT / "documented_failures_arrows.csv")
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
        if "any_part_failed" in r and r["any_part_failed"] not in ANY_PART_FAILED:
            problems.append(f"{case}: unknown any_part_failed {r['any_part_failed']!r}")
        if case not in checks or case not in autopsy:
            problems.append(f"{case}: no check row or no autopsy row")
            continue
        problems += [f"{case}: {p}" for p in 
                     arrow_problems(r, arrows.get(case), "also_in_loop" in r or case in fa.RINGS_STATED)]
        if (r["conditions_source"] == "nothing read" or "not opened" in r["conditions_source"]) != \
                (checks[case]["status"] == "NOT REACHED"):
            problems.append(f"{case}: conditions_source and check status disagree on whether it was read")
        if checks[case]["status"] not in STATUS:
            problems.append(f"{case}: unknown status {checks[case]['status']!r}")
        if autopsy[case]["part_state"] not in PART_STATE:
            problems.append(f"{case}: unknown part_state {autopsy[case]['part_state']!r}")
        problems += [f"{case}: {p}" for p in hid_problems(autopsy[case], r["conditions_source"])]
        problems += [f"{case}: empty autopsy {k}" for k, v in autopsy[case].items() if not v]
        if checks[case]["status"] == "NOT REACHED" and autopsy[case]["part_state"] != "VOID":
            problems.append(f"{case}: report not reached but part_state is filled")
    problems += [f"{c}: check or autopsy row without a table row"
                 for c in (set(checks) | set(autopsy)) - set(ids)]
    problems += [f"{c}: arrows without a table row" for c in set(arrows) - set(ids)]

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

    every = [a for case in arrows.values() for a in case]
    closed = sorted(c for c in arrows if fa.part(arrows[c]) and fa.loop(arrows[c]))
    note = (ROOT / "documentation" / "documented_failures_loops_DRAFT.md").read_text(encoding="utf-8")
    if f"Rings the arrows close: {', '.join(closed)}." not in note:
        problems.append(f"loops note: the arrows close {', '.join(closed)}")
    index = (ROOT / "documentation" / "documented_failures_INDEX.md").read_text(encoding="utf-8")
    if f"Arrows by tie: {tally(a['tie'] for a in every)}." not in index:
        problems.append("index: the arrow totals differ from the table")
    hidden = tally(hid(r["what_hid_it"]) or "unknown" for r in autopsy.values())
    if f"What hid it: {hidden}." not in index:
        problems.append("index: the totals for what hid it differ from the autopsy file")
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
    print("arrows:    ", tally(a["tie"] for a in every), "| ties:", tally(a["checked"] for a in every))
    print("rings:     ", ", ".join(closed))
    print("evidence:  ", tally(r["evidence"] for r in rows))
    print("conditions:", tally(named(r["conditions"]) for r in rows))
    cause = [r for r in rows if r["evidence_as_received"] == "CAUSE"]
    print("CAUSE as received:", len(cause), "->", tally(
        r["evidence"] + (f" ({named(r['conditions'])})" if r["evidence"] == "FAILED HERE" else "")
        for r in cause))
    print("check:     ", tally(r["status"] for r in checks.values()))
    print("part_state:", tally(r["part_state"] for r in autopsy.values()))
    print("what hid it:", hidden)
    for p in problems:
        print("PROBLEM", p)
    print("OK: the files agree with each other. No row was compared with its report here."
          if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
