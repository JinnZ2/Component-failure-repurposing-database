"""Check the three study-lead tables before posting. Standard library only. Reads files, changes nothing.

    python3 -I tools/check_study_leads.py .

The tables are matrices/study_leads.csv, matrices/feasibility_samples.csv and
matrices/explanation_gaps.csv. They hold stalled ideas and experiments from other
repositories, not component failures: matrices/failure_shapes.csv stays as it is, and
software and code failures stay out of that one.

Rules, in the order the checker applies them:

    1. the header is exactly the fields below, in order
    2. every slot is filled; a slot with nothing in it reads VOID, it is never left blank
    3. the commit is a full 40-character revision, so a row can be read again later
    4. a lead's stop kind is one of the six; the six are kept apart on purpose,
       because does not generalise, no support found and unmeasured are not the same thing
    5. a lead with no conditions recorded says FAILED HERE in its status, never a cause
    6. the status carries one of the tags
    7. a quote is present where the table rests on one, and it is the source's own words
    8. a person is named as the owner or as JinnZ2, never otherwise
    9. an explanation-gap row is marked as a reading, so it is never read as a scope edge
   10. a lead with no conditions states no cause anywhere in the row: not beside FAILED HERE,
       not in Stopped here, not in Status. Blaming a part without the conditions that led to it
       would be negligent reasoning, so the row says FAILED HERE and leaves the cause VOID
   11. a lead's second stop kind is VOID or one of the six, and not a repeat of the first
   12. Stopped here is marked as the file's own result or as a reading, and a reading
       carries the exception the file states
   13. a quote is not cut short: no trailing ellipsis in a quote or trace cell
"""
import csv
import re
import sys
from pathlib import Path

LEAD_FIELDS = ["Id", "Repo", "Path", "Lines", "Commit", "Lead", "Tried", "Stopped here", "Stopped here is", "Exception the file states", "Conditions", "Stop kind", "Second stop kind", "May still be good for (PROPOSED)", "Next experiment", "What would settle it", "Figures not in the cited file", "Still missing", "Status"]
FEAS_FIELDS = ["Id", "Repo", "Path", "Lines", "Commit", "Sample", "The curious thing", "One way it could be done", "Scope of that way", "Where it stops", "What new evidence replaces it", "Method could be reused for", "Next experiment", "Basis", "Status"]
GAP_FIELDS = ["Id", "Repo", "Path", "Lines", "Commit", "Reads as", "What reads small", "Quote", "Why that reads small", "Trace left by the earlier run", "Trace path", "Trace lines", "Trace quote", "Where building starts", "Open question for the owner", "Status"]

STOPPED_IS = {"the file's own result", "my reading of it"}
# Causal language. A cause may only stand where the conditions that led to it stand with it.
CAUSE = re.compile(r"\b(because|caused by|the cause of|due to|owing to|resulted from|results from|led to|root cause|stems from|brought about by|on account of|to blame|explained by)\b", re.I)
CUT = re.compile(r"(\u2026|\.\.\.)\s*$")
STOP_KINDS = {"REFUTED_HERE", "NO_GENERALIZE", "NO_SUPPORT_FOUND", "UNMEASURED", "NOT_BUILT", "SUPERSEDED"}
READS = {"LIST", "ENUM", "YES_NO", "SEQUENCE", "ONE_NUMBER", "FROZEN_CONSTANT", "STUB"}
STATUS = re.compile(r"(OBSERVED|DERIVED|PROPOSED|OWED|FAILED HERE|EXPLANATION GAP\?)(?=$|\s*[(;,])")
COMMIT = re.compile(r"^[0-9a-f]{40}$")
ID = re.compile(r"^(SL|FS|EG)-[0-9a-f]{8}$")
BLANK = {"", "none", "n/a", "na", "-", "?"}  # TODO and FIXME are trace kinds here, so they are not blank
# A person is named one of two ways here and no other, whatever an agent reads elsewhere.
PERSON = {"the owner", "jinnz2", "the operator", "the owner's", "jinnz2's"}
ATTRIBUTION = re.compile(r"\b(?:author|written by|reported by|measured by|run by|signed off by|handed over by|credit to)\s*[:=]?\s+([A-Z][a-z]+)\b")
ALLOWED_AFTER = {"The", "JinnZ2", "Claude", "Perplexity", "Manus", "GPT", "Kimi", "Gemini", "Grok", "Indus", "Vibe", "Luna", "Jais", "Aisha", "DeepSeek", "GLM"}
PRIVATE = {
    "network address": r"\b\d{1,3}(\.\d{1,3}){3}\b",
    "home or system path": r"(?<![\w:/.])/(home|etc|var|root|usr|Users)/\w",
}


def problems(rows, header, fields, kind):
    out = []
    if header != fields:
        out.append("header: expected %s, found %s" % (fields, header))
        return out
    for i, row in enumerate(rows, start=2):
        where = "%s row %d (%s)" % (kind, i, row.get("Id", "no id"))
        for field in fields:
            value = (row.get(field) or "").strip()
            if value.lower() in BLANK:
                out.append("%s: %s is empty; write VOID instead" % (where, field))
        if not ID.match((row.get("Id") or "").strip()):
            out.append("%s: Id is not a content id such as SL-1a2b3c4d" % where)
        if not COMMIT.match((row.get("Commit") or "").strip()):
            out.append("%s: Commit is not a full 40-character revision" % where)
        status = (row.get("Status") or "")
        if not STATUS.search(status):
            out.append("%s: Status carries no tag" % where)
        if kind == "lead":
            if (row.get("Stop kind") or "").strip() not in STOP_KINDS:
                out.append("%s: Stop kind %r is not one of the six" % (where, row.get("Stop kind")))
            conditions = (row.get("Conditions") or "").strip()
            no_conditions = conditions == "VOID" or conditions.lower() in BLANK
            if no_conditions and "FAILED HERE" not in status:
                out.append("%s: no conditions recorded, so Status says FAILED HERE, not a cause" % where)
            if not no_conditions and "FAILED HERE" in status:
                out.append("%s: conditions are recorded, so FAILED HERE does not belong in Status" % where)
            if no_conditions:
                # rule 10: with no conditions, no cell of the row may state a cause,
                # whether it stands beside FAILED HERE or only in Stopped here.
                for field in ("Stopped here", "Status", "Conditions", "Exception the file states"):
                    found = CAUSE.search(row.get(field) or "")
                    if found:
                        out.append("%s: %s states a cause (%r) with no conditions recorded; say FAILED HERE and leave the cause VOID"
                                   % (where, field, found.group(1)))
            second = (row.get("Second stop kind") or "").strip()
            if second != "VOID" and second not in STOP_KINDS:
                out.append("%s: Second stop kind %r is not VOID or one of the six" % (where, second))
            if second != "VOID" and second == (row.get("Stop kind") or "").strip():
                out.append("%s: Second stop kind repeats the first; a row needs two kinds only when two apply" % where)
            stopped_is = (row.get("Stopped here is") or "").strip()
            if stopped_is not in STOPPED_IS:
                out.append("%s: Stopped here is %r; write the file's own result or my reading of it" % (where, stopped_is))
            if stopped_is == "my reading of it" and (row.get("Exception the file states") or "").strip() == "VOID":
                out.append("%s: Stopped here is a reading, so Exception the file states cannot be VOID" % where)
        if kind == "gap":
            if (row.get("Reads as") or "").strip() not in READS:
                out.append("%s: Reads as %r is not one of the seven shapes" % (where, row.get("Reads as")))
            if "EXPLANATION GAP?" not in status:
                out.append("%s: Status must say EXPLANATION GAP?, so the row is not read as a scope edge" % where)
            for field in ("Quote", "Trace quote"):
                value = (row.get(field) or "").strip()
                if len(value) < 8:
                    out.append("%s: %s is too short to be the source's own words" % (where, field))
                if CUT.search(value):
                    out.append("%s: %s is cut short; a quote is the source's own words, whole" % (where, field))
        for field in fields:
            value = row.get(field) or ""
            for name, pattern in PRIVATE.items():
                if re.search(pattern, value):
                    out.append("%s: %s holds a %s" % (where, field, name))
            for match in ATTRIBUTION.finditer(value):
                if match.group(1) not in ALLOWED_AFTER:
                    out.append("%s: %s names a person as %r; write the owner or JinnZ2" % (where, field, match.group(1)))
    return out


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return list(reader), list(reader.fieldnames or [])


def main(root):
    root = Path(root)
    tables = [
        ("matrices/study_leads.csv", LEAD_FIELDS, "lead"),
        ("matrices/feasibility_samples.csv", FEAS_FIELDS, "sample"),
        ("matrices/explanation_gaps.csv", GAP_FIELDS, "gap"),
    ]
    found = []
    for name, fields, kind in tables:
        path = root / name
        if not path.exists():
            found.append("%s is missing" % name)
            continue
        rows, header = read(path)
        if not rows:
            found.append("%s has no rows" % name)
        found += problems(rows, header, fields, kind)
        print("%s: %d rows" % (name, len(rows)))
    for line in found:
        print("PROBLEM " + line)
    print("%d problems" % len(found))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
