"""Check matrices/failure_shapes.csv before posting. Standard library only. Reads one file, changes nothing."""
import csv
import re
import sys
from pathlib import Path

LAYERS = {"material", "dependency"}
# One of the four tags, alone or followed by a bracket, a semicolon or a comma. OBSERVEDLY is not a tag.
STATUS = re.compile(r"(OBSERVED|DERIVED|PROPOSED|OWED)(?=$|\s*[(;,])")
FIELDS = ["Case", "Layer", "Happened", "Relation", "What hides it", "Check", "Source", "Status"]
NO_SOURCE = {"void", "none", "n/a", "na", "unknown", "tbd", "todo", "missing", "no source", "not known", "?", "-"}
# The same thing in a sentence: "not known yet", "to be found". Only asked of a Source with no address or path. "No. 12 report" is a source.
SAYS_NO_SOURCE = re.compile(r"(not?|none|nothing|unknown|void|missing|tbd|todo|pending|to be|still)\b(?!\.\s*\d)", re.I)
# Text that belongs in a private report to a system's owner, not in this table.
PRIVATE = {
    "vulnerability number": r"\b(CVE|GHSA)-[\w-]+",
    "network address": r"\b\d{1,3}(\.\d{1,3}){3}\b|\b([0-9a-f]{1,4}:){3,7}[0-9a-f]{1,4}\b|\b[0-9a-f]{1,4}(:[0-9a-f]{1,4})*::[0-9a-f:]*",
    # Three numbers with dots, unless a drawing, section or the like is named just before. A bare ">= 5 N" is a load.
    "software version": r"[<>=~]=\s*v?\d+\.\d+\.\d+|==\s*\d+(\.\d+)?\s*$|(?<![\d.])\d+\.\d+\.\d+(?![\d.])",
    "home or system path": r"(?<![\w:/.])/(home|etc|var|root|usr|Users)/\w",
}
REFERENCE = re.compile(r"\b\d{1,2}\.\d{1,2}\.(19|20)\d\d\b|\b(19|20)\d\d\.(0?[1-9]|1[0-2])\.(0?[1-9]|[12]\d|3[01])\b(?![\d.])|\b(procedure|task|step|work card|card|bulletin|drawing|dwg|section|sec|figure|fig|table|clause|paragraph|para|chapter|part|item|sheet|detail|appendix)\.?\s+(no\.?\s*)?\d+\.\d+\.\d+(?![\d.])", re.I)
# Let through above, but the same three numbers could be a version, so a person reads them once more.
COULD_BE_VERSION = re.compile(r"(?<![\d.])\d+\.\d+\.\d+(?![\d.])")
# Words that often mean software. They prove nothing, so they only ask for a second look.
LOOK = re.compile(r"\b(software|firmware|code|script|program|formatter|parser|compiler|scheduler|thread|server|database|sql|query|login|password|token|signing key|credential|package|library|api|python|heap|buffer overflow|memory corruption|exploit|malware)\b", re.I)


def problems(rows, header):
    if header != FIELDS:
        return [f"header is {header}"]
    if not rows:
        return ["no rows"]
    out = []
    seen = {}
    for i, r in enumerate(rows, 2):
        same = seen.setdefault(tuple((r[f] or "").strip() for f in FIELDS), i)
        if same != i:
            out.append(f"line {i}: the same row as line {same}")
        if r.get(None):
            out.append(f"line {i}: more cells than the header has")
        for f in FIELDS:
            if not (r[f] or "").strip():
                out.append(f"line {i}: {f} is empty, write VOID")
        if r["Layer"] not in LAYERS:
            out.append(f"line {i}: layer {r['Layer']!r} is outside material/dependency")
        tag = STATUS.match((r["Status"] or "").strip())
        if not tag:
            out.append(f"line {i}: status {r['Status']!r} is not one of the four tags")
        source = (r["Source"] or "").strip()
        no_source = source.strip(".").lower() in NO_SOURCE or ("/" not in source and SAYS_NO_SOURCE.match(source))
        if no_source and not (tag and tag[1] in ("PROPOSED", "OWED")):
            out.append(f"line {i}: no source, so it can only be PROPOSED or OWED")
        if (r["Happened"] or "").strip().strip(".").lower() in NO_SOURCE and tag and tag[1] in ("OBSERVED", "DERIVED"):
            out.append(f"line {i}: nothing in Happened, so it can't be {tag[1]}")
        for f in FIELDS:
            text = REFERENCE.sub(" ", r[f] or "")
            for name, pat in PRIVATE.items():
                if f == "Source" and name != "vulnerability number":
                    continue
                if re.search(pat, text, re.I):
                    out.append(f"line {i}: {f} looks like it holds a {name}")
    return out


def looks(rows):
    """Not problems. Lines a person should read once more."""
    out = []
    for i, r in enumerate(rows, 2):
        if (r.get("Status") or "").startswith(("OBSERVED", "DERIVED")) and "/" not in (r.get("Source") or ""):
            out.append(f"LOOK line {i}: Source gives no address or path. Could a reader find it?")
        for f in FIELDS:
            hit = LOOK.search(r.get(f) or "") if f not in ("Source", "Status") else None
            if hit:
                out.append(f"LOOK line {i}: {f} says {hit[0]!r}. Is the thing that failed something you can touch?")
            for ref in REFERENCE.finditer(r.get(f) or "") if f != "Source" else ():
                if COULD_BE_VERSION.search(ref[0]) and not re.fullmatch(r"\d{1,2}\.\d{1,2}\.(19|20)\d\d", ref[0]):
                    out.append(f"LOOK line {i}: {f} says {ref[0]!r}. Is that a drawing, a procedure or a date, and not a software version?")
    return out


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "matrices/failure_shapes.csv"
    with open(path, newline="", encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        rows = list(rd)
        found = problems(rows, rd.fieldnames)
    for p in found + ([] if found else looks(rows)):
        print(p)
    print(f"{len(rows)} rows, {len(found)} problems. What each row is about: not checked here, a person reads it")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
