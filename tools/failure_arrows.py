#!/usr/bin/env python3
"""Read the arrows behind a documented failure. Standard library only.

    python3 tools/failure_arrows.py CAP-009        draw one case
    python3 tools/failure_arrows.py --mistakes     list the known drawing mistakes

The record is matrices/documented_failures_arrows.csv, one arrow a line:

    case_id, from, to, tie, checked, basis

SHOWN      the report says the one led to the other
MAY        the report says only that the one can, could or may lead to the other
NOT TIED   both are in the report, or in the row, and nothing read ties them
VOID       nothing is named behind this step (the arrow starts at VOID)

A node that opens with "PART: " is the thing the row is about, one per case. A
node that opens with a kind ("heat: ...") is a condition. "guard: ..." is what
should have stopped it: it let something through, it did not push. "gauge: ..."
is something that was read or tested. Every other node is a state or an event.

The label and the conditions in the tables are worked out from the arrows, by
label() and conditions() below. This can show that a drawing is wrong. It
cannot show that a drawing is right: that is in the report.
"""
import csv
import re
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "matrices"
COLUMNS = ["case_id", "from", "to", "tie", "checked", "basis"]
KINDS = ("load", "heat", "water", "age", "install", "input", "make", "upkeep", "dirt",
         "radiation", "access", "guard")
# how far each tie was checked. SHOWN needs somebody to have read it.
CHECKED = {"SHOWN": ("WORDS HELD", "READ EARLIER"),
           "MAY": ("WORDS HELD", "READ EARLIER"),
           "NOT TIED": ("LOOKED", "NOT LOOKED", "NOT READ"),
           "VOID": ("LOOKED", "NOT READ")}
UNREAD = ("quoted phrase in this table; report not opened", "index entry only", "nothing read")
# an arrow that carries a push, sure or only possible
PUSH = ("SHOWN", "MAY")
# Outside the loops table a ring is refused, unless the report itself describes one.
RINGS_STATED = {"CAP-023"}
# These say what kind of record it is. A person sets them; the arrows cannot.
SET_BY_HAND = ("STUDY", "HAZARD", "CONTEXT", "CLEARED", "DEFECT ONLY", "ALLEGED")
NO_CAUSE = re.compile(r"\b(unknown|undetermined|not known|not determined|unexplained)\b", re.I)
SMALL = {"with", "that", "from", "into", "were", "have", "been", "when", "than", "this", "over"}


def kind(node):
    """The kind a condition opens with, or '' for a plain state or event."""
    head = node.split(": ", 1)[0]
    return head if ": " in node and head in KINDS else ""


def part(arrows):
    """The one PART node of a case, or None."""
    names = {n for a in arrows for n in (a["from"], a["to"]) if n.startswith("PART: ")}
    return names.pop() if len(names) == 1 else None


def walk(arrows, start, back=False):
    """Every node reached from start along SHOWN and MAY arrows, start itself only if a ring returns to it."""
    step = defaultdict(list)
    for a in arrows:
        if a["tie"] in PUSH:
            step[a["to"] if back else a["from"]].append(a["from"] if back else a["to"])
    seen, edge = [], [start]
    while edge:
        for node in step[edge.pop(0)]:
            if node not in seen:
                seen.append(node)
                edge.append(node)
    return seen


def loop(arrows):
    """True if the arrows leave the part and come back to it."""
    name = part(arrows)
    return name in walk(arrows, name)


def rings(arrows):
    """Every node that sits on a ring."""
    return sorted({a["from"] for a in arrows if a["from"] in walk(arrows, a["from"])})


def surely(arrows, name):
    """True if one unbroken line of SHOWN arrows runs from a start to the part. A start is what nothing pushes."""
    up = set(walk(arrows, name, back=True)) | {name}
    push = [a for a in arrows if a["tie"] in PUSH and a["to"] in up]
    if all(a["tie"] == "SHOWN" for a in push):
        return True
    edge = [n for n in up if kind(n) != "guard" and n not in {a["to"] for a in push}]
    sure = set(edge)
    while edge:
        here = edge.pop()
        for a in push:
            if a["from"] == here and a["tie"] == "SHOWN" and a["to"] not in sure:
                sure.add(a["to"])
                edge.append(a["to"])
    return name in sure


def label(arrows, unread=False):
    """CAUSE: something pushed the part, and the part pushed something else.
    POSSIBLE CAUSE: the same, but every way into the part crosses a MAY arrow.
    FAILED HERE: the part pushed something else; what pushed the part is not shown.
    FAILURE FOUND: the part's failure is recorded and nothing is shown to follow from it."""
    name = part(arrows)
    if unread:
        return "FAILED HERE"
    if not [n for n in walk(arrows, name) if n != name]:
        return "FAILURE FOUND"
    pushed = [n for n in walk(arrows, name, back=True) if n != name and kind(n) != "guard"]
    if not pushed:
        return "FAILED HERE"
    return "CAUSE" if surely(arrows, name) else "POSSIBLE CAUSE"


def conditions(arrows, unread=False):
    """The conditions cell, in the order the arrows stand in the file."""
    name = part(arrows)
    order = [n for a in arrows for n in (a["from"], a["to"])]
    order = [n for i, n in enumerate(order) if n not in order[:i]]
    loose = [n for n in order if kind(n) and any(
        a["from"] == n and a["to"] == name and a["tie"] == "NOT TIED" for a in arrows)]
    if unread:
        return "NOT READ" + (": " + "; ".join(loose) if loose else "")
    up = walk(arrows, name, back=True)
    tied = {a["from"] for a in arrows if a["tie"] in PUSH}
    found = [n for n in order if (kind(n) and n in up) or (kind(n) == "guard" and n in tied)]
    open_ends = [a["to"] for a in arrows if a["from"] == "VOID" and a["to"] != name and a["to"] in up]
    found += [f"VOID behind {n}" for n in open_ends]
    if found:
        return "; ".join(found)
    return "NOT TIED: " + "; ".join(loose) if loose else "VOID"


def witnesses(arrows):
    """(gauges, separate witnesses): the most gauges that share no source upstream."""
    gauges = sorted({n for a in arrows for n in (a["from"], a["to"]) if n.startswith("gauge: ")})
    source = {g: set(walk(arrows, g, back=True)) | {g} for g in gauges}
    for size in range(len(gauges), 1, -1):
        for some in combinations(gauges, size):
            if all(not source[x] & source[y] for x, y in combinations(some, 2)):
                return len(gauges), size
    return len(gauges), min(len(gauges), 1)


def words(node):
    text = node.split(": ", 1)[1] if ": " in node else node
    return {w[:5] for w in re.findall(r"[a-z]{4,}", text.lower())} - {w[:5] for w in SMALL}


def problems(arrows, unread=False, loops_table=False):
    """What is wrong with the drawing of one case. An empty list is not proof."""
    found, name = [], part(arrows)
    if name is None:
        return ["needs exactly one PART node"]
    pairs = [(a["from"], a["to"]) for a in arrows]
    if len(set(pairs)) < len(pairs):
        found.append("the same arrow is drawn twice")
    for a in arrows:
        src, dst, tie = a["from"], a["to"], a["tie"]
        if tie not in CHECKED or a["checked"] not in CHECKED[tie]:
            found.append(f"{tie} / {a['checked']}: that pair cannot stand ({src} -> {dst})")
        if (src == "VOID") != (tie == "VOID") or dst == "VOID" or src == dst or not a["basis"]:
            found.append(f"badly drawn arrow: {src} -> {dst}")
        if unread and a["checked"] != "NOT READ":
            found.append(f"unread counted as read: {src} -> {dst}")
        if not unread and a["checked"] == "NOT READ":
            found.append(f"NOT READ, but the report was opened: {src} -> {dst}")
        if tie in PUSH and dst == name and words(src) and words(src) <= words(dst):
            found.append(f"the part drawn as its own cause: {src}")
    down, up = walk(arrows, name), walk(arrows, name, back=True)
    if not loops_table:
        found += [f"effect read as cause, or a ring outside the loops table: {n}" for n in rings(arrows)]
    found += [f"effect read as cause: {n} sits downstream of the part"
              for n in down if kind(n) and n not in up]
    found += [f"an unknown drawn as a cause: {n}" for n in up if n != name and NO_CAUSE.search(n)]
    into = defaultdict(set)
    for a in arrows:
        into[a["to"]].add(a["tie"])
    if not into[name]:
        found.append("nothing drawn into the part: draw VOID, or what led to it")
    found += [f"missing start: nothing drawn behind {n}, draw VOID"
              for n in up if n != name and not kind(n) and not into[n] & {"SHOWN", "MAY", "VOID"}]
    found += [f"VOID behind {n}, which has an arrow into it"
              for n in into if "VOID" in into[n] and into[n] & set(PUSH)]
    near, edge = {name}, [name]
    while edge:
        here = edge.pop()
        for src, dst in pairs:
            for x, y in ((src, dst), (dst, src)):
                if x == here and y != "VOID" and y not in near:
                    near.add(y)
                    edge.append(y)
    found += [f"loose piece, joined to nothing: {n}" for n in into if n not in near]
    return found


def read(path=ROOT / "documented_failures_arrows.csv"):
    cases = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            cases[row["case_id"]].append(row)
    return cases


def main(args):
    if args == ["--mistakes"]:
        with open(ROOT / "documented_failures_error_patterns.csv", newline="", encoding="utf-8") as handle:
            for r in csv.DictReader(handle):
                print(f"{r['pattern']}\n    should be: {r['what_the_arrows_should_be']}\n"
                      f"    got drawn: {r['what_got_drawn']}\n    checker:   {r['can_the_checker_see_it']}")
        return 0
    cases = read()
    if not args or any(a not in cases for a in args):
        print(__doc__)
        return 2
    mark = {"SHOWN": "==>", "MAY": "=?>", "NOT TIED": "- ->", "VOID": "==>"}
    for case in args:
        arrows = cases[case]
        unread = all(a["checked"] == "NOT READ" for a in arrows)
        print(case)
        for a in arrows:
            print(f"  {a['from']}  {mark[a['tie']]}  {a['to']}\n        {a['tie']}, {a['checked']}: {a['basis']}")
        print(f"  conditions: {conditions(arrows, unread)}\n  worked out: {label(arrows, unread)}"
              f"{'  LOOP' if loop(arrows) else ''}")
        gauges, separate = witnesses(arrows)
        if gauges > 1:
            print(f"  {gauges} gauges, {separate} separate witness(es)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
