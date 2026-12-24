"""Check matrices/failure_shapes.csv before posting. Standard library only. Reads one file, changes nothing."""
import csv
import re
import sys
from pathlib import Path

LAYERS = {"material", "dependency"}
STATUS = ("OBSERVED", "DERIVED", "PROPOSED", "OWED")
FIELDS = ["Case", "Layer", "Happened", "Relation", "What hides it", "Check", "Source", "Status"]
# Text that belongs in a private report to a system's owner, not in this table.
PRIVATE = {
    "vulnerability number": r"\b(CVE|GHSA)-[\w-]+",
    "network address": r"\b\d{1,3}(\.\d{1,3}){3}\b",
    "software version": r"\bv?\d+\.\d+\.\d+\b|[<>=]=\s*\d",
    "home or system path": r"(?<![\w:/.])/(home|etc|var|root|usr|Users)/",
}


def problems(rows, header):
    out = []
    if header != FIELDS:
        out.append(f"header is {header}")
        return out
    for i, r in enumerate(rows, 2):
        if r.get(None):
            out.append(f"line {i}: more cells than the header has")
        for f in FIELDS:
            if not (r[f] or "").strip():
                out.append(f"line {i}: {f} is empty, write VOID")
        if r["Layer"] not in LAYERS:
            out.append(f"line {i}: layer {r['Layer']!r} is outside material/dependency")
        if not (r["Status"] or "").startswith(STATUS):
            out.append(f"line {i}: status {r['Status']!r} has no tag")
        if (r["Source"] or "").strip() == "VOID" and not (r["Status"] or "").startswith(("PROPOSED", "OWED")):
            out.append(f"line {i}: no source, so it can only be PROPOSED or OWED")
        for f in FIELDS:
            for name, pat in PRIVATE.items():
                if f == "Source" and name != "vulnerability number":
                    continue
                if re.search(pat, r[f] or "", re.I):
                    out.append(f"line {i}: {f} looks like it holds a {name}")
    return out


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "matrices/failure_shapes.csv"
    with open(path, newline="", encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        rows = list(rd)
        found = problems(rows, rd.fieldnames)
    for p in found:
        print(p)
    print(f"{len(rows)} rows, {len(found)} problems")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
