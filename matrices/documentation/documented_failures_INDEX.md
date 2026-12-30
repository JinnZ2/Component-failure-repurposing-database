# Documented failures: index of the 15 family files

This is the corrected copy. The index as received is an earlier commit in the history of this path.
The counts are of the corrected tables. `tools/check_documented_failures.py` compares them with the files.

Same columns in every table: case_id, subtype, failure_mode, event_summary, source, report_id,
year, country, evidence, report_phrase, url, then three added on 2026-12-24:
evidence_as_received, conditions, conditions_source. Software and security add damage_reached,
robotics adds robot_state, loops adds sense, compare, act, delay, also_in_loop, any_part_failed.

Evidence labels:

- **CAUSE**: something is shown to have pushed the part, and the part is shown to have pushed something else.
- **POSSIBLE CAUSE** (the owner's word, 2026-12-28) — the same drawing, but every way into the part crosses an arrow the report gives only as "can", "could" or "may". Most are recall notices: a risk stated for a whole model, not a finding on one broken thing.
- **FAILURE FOUND**: the part's failure is recorded, and nothing is shown to follow from it.
- **CONTEXT**: examined, not attributed.
- **HAZARD**: stored energy or exposure.
- **ALLEGED**: a press report or a register entry; no finding.
- **FAILED HERE** (the owner's rule, 2026-12-24) — the arrows leave the part and nothing is shown to have pushed it, or nobody has read the report yet. In a robotics row the part is the motion that hurt someone; the label does not say the robot was faulty.
- **CLEARED** — the report was read and the part or robot named in the row did not fail.
- **DEFECT ONLY** (added by Claude, PROPOSED) — a part was faulty, or could be, or misbehaved, and the report records no failure of it.
- **STUDY** (added by Claude, PROPOSED) — a survey, a set of laboratory tests or a general lesson, not one event.

CAUSE, POSSIBLE CAUSE, FAILED HERE and FAILURE FOUND are worked out from the arrows in `matrices/documented_failures_arrows.csv`. The other labels say what kind of record it is and are set by hand.

## The arrows are the record

What pushed what is kept as arrows, one a line, in `matrices/documented_failures_arrows.csv`:
case_id, from, to, tie, checked, basis. The labels and the `conditions` cells are a reading aid worked
out from them. If a stored label and the arrows disagree, the checker fails.

```
VOID ==> internal arcing ==> PART: dielectric breaks down ==> casing ruptures ==> explosion ==> blackout
                                                                    ^
guard: the current imbalance protection was not working ------------|
```

That is CAP-009. `python3 tools/failure_arrows.py CAP-009` prints any case with the basis of each arrow.

A node that opens with `PART: ` is the thing the row is about. A node that opens with a kind is a condition:
load, heat, water, age, install, input, make, upkeep, dirt, radiation, access (how an intruder got in), or
guard (what should have stopped it). Every other node is a state or an event.

| tie | means |
|---|---|
| SHOWN | the report itself says the one led to the other. "Likely" and "probable" are findings and stay here |
| MAY | the report says only that the one can, could or may lead to the other, and nowhere read says that it did |
| NOT TIED | both are in the report or the row, and nothing read ties them. "Possibly", "suspected", one party's belief and a factor of the accident stay here |
| VOID | nothing is named behind this step |

| checked | means |
|---|---|
| WORDS HELD | the words are in `basis`, or in the row's `report_phrase` |
| READ EARLIER | the tie was read in the report on 2026-12-24 and the words were not kept. Weaker: look again before leaning on it |
| LOOKED | the report, or the part of it that could be read, was looked at for this tie and does not give it |
| NOT LOOKED | the row's own text; nobody looked for this step |
| NOT READ | nobody opened the report |

How a label comes out:

- something other than a guard ==> the part ==> something else: **CAUSE**
- the same, with a MAY arrow on every way into the part: **POSSIBLE CAUSE**
- nothing, or only a guard, ==> the part ==> something else: **FAILED HERE**
- the part's failure is recorded and nothing is shown to follow from it: **FAILURE FOUND**
- nobody opened the report: **FAILED HERE**, whatever is drawn

Wear, tarnish or a crack is a state on the way, not a start. It is drawn, with VOID behind it where the report stops.
The part is never drawn as its own cause.

A guard does not fit as a push: it let something through. It is drawn as an arrow to what it let through, and it
never makes a row CAUSE by itself. That is the one old column that does not turn into an arrow cleanly.

These arrows were drawn by Claude from the reports. Two other model families looked at a part of them, each without
seeing the other's answer: Gemini at 20 rows (71 arrows), GPT at 24 rows (79 arrows), 26 rows between them, 18 seen by both.
Neither passed them. What held up at the reports is in, and `documented_failures_changes.md` says which points did not.
The other 397 rows have had no outside look at their arrows. The rows as changed here have not been looked at again.

## The conditions rule

Blaming a part without the conditions that led to it is negligence in reasoning. Three more columns carry that:

- `conditions`: the conditions the arrows show upstream of the part.
- `conditions_source`: how much was read to find them.
- `evidence_as_received`: the label before this rule and before the corrections.

A conditions cell can also say:

- **VOID**: the report, or the part of it that could be read, names no condition.
- **VOID behind ...**: a state led to the failure, and nothing is named behind that state.
- **NOT READ**: nobody could open the report. That is not the same as a report that names none.
- **NOT TIED**: the report states a circumstance and does not tie it to the failure.

No condition is guessed from the part type. VOID on a row read by excerpt is weaker than VOID on a whole report.

## Mistakes to look for

`matrices/documented_failures_error_patterns.csv` lists the ways these rows were drawn wrong, and says which ones the
checker can see. OK from the checker means the files agree with each other. It does not mean the rest were looked for.
See [the drawings](documented_failures_error_patterns.md).

What became of the rows that came in as CAUSE:

| now | rows |
|---|---|
| CAUSE | 91 |
| POSSIBLE CAUSE | 25 |
| FAILED HERE VOID | 77 |
| FAILED HERE NOT READ | 28 |
| FAILED HERE NOT TIED | 22 |
| FAILURE FOUND | 11 |
| FAILED HERE, only a guard is named | 9 |
| CONTEXT | 3 |
| DEFECT ONLY | 3 |
| CLEARED | 1 |
| STUDY | 1 |
| **came in as CAUSE** | 271 |

15 more rows say CAUSE, and one POSSIBLE CAUSE, that came in under another label. No CAUSE row rests on a guard alone, or on a report nobody opened.

Arrows by tie: SHOWN 722 · NOT TIED 229 · VOID 187 · MAY 77.

Arrows by how the tie was checked: WORDS HELD 617 · LOOKED 266 · READ EARLIER 182 · NOT READ 137 · NOT LOOKED 13.

## What hid it

`documented_failures_autopsy.csv` holds what kept each failure from being seen, where the report says so. ABSENCE: nothing was there to see it.
PARTIAL: something was seen and taken for the whole, or for something else. PERFECT READING: a check said all was well and it was not.

What hid it: READ, SILENT 177 · ABSENCE 64 · NOT OPENED 62 · PARTIAL 59 · PERFECT READING 38 · NOT ASKED 23.

- Filled: 161. 58 have words matched letter for letter to the report text, 101 have words that came through a page reader, 2 were read earlier and the words were not kept.
- READ, SILENT: 177. 106 of these reports were read by excerpt, in part or as a copy, so silence there is weaker.
- NOT ASKED: 23. Opened earlier for the other fields; they could not be opened again for this one.
- NOT OPENED: 62. Nobody has opened the report.
- In 10 rows several gauges, tests or people agreed and shared a source: PWR-013, DIO-011, DIO-026, SEN-004, SEN-005, SEN-006, ELM-014, SW-017, SW-018, ROB-028. SEN-004 is the plain case: the report calls its three airspeed systems completely independent, and one ice reached all three.

What another model family read, all at commit 485b15b, before the arrows: not in the sample 385 · GPT: excerpt 12 · GPT: excerpt; Gemini: excerpt 11 · NOT REVIEWED 8 · GPT: report 6 · GPT: report; Gemini: excerpt 1.
The column `second_reader` in the checks file says it row by row. NOT REVIEWED marks a row that was in the review sample and that no other family opened.

| family | rows | CAUSE | POSSIBLE CAUSE | FAILED HERE | FAILURE FOUND | ALLEGED | CONTEXT | HAZARD | STUDY | DEFECT ONLY | CLEARED | report not reached |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| capacitors | 49 | 9 | 0 | 20 | 7 | 0 | 2 | 8 | 0 | 2 | 1 | 7 |
| connectors | 31 | 10 | 7 | 6 | 2 | 0 | 1 | 0 | 4 | 1 | 0 | 2 |
| diodes | 28 | 6 | 0 | 17 | 1 | 0 | 2 | 0 | 1 | 1 | 0 | 4 |
| electromechanical | 32 | 11 | 3 | 16 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| inductors | 16 | 6 | 3 | 4 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| integrated_circuits | 17 | 2 | 2 | 8 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 2 |
| loops_DRAFT | 6 | 5 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| power_components | 57 | 8 | 2 | 31 | 3 | 0 | 3 | 9 | 0 | 0 | 1 | 6 |
| resistors | 29 | 10 | 1 | 10 | 4 | 0 | 2 | 1 | 0 | 1 | 0 | 1 |
| robotics | 38 | 2 | 0 | 19 | 1 | 11 | 1 | 0 | 1 | 0 | 3 | 12 |
| security_DRAFT | 7 | 3 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| sensors | 37 | 9 | 3 | 13 | 3 | 0 | 3 | 0 | 5 | 1 | 0 | 0 |
| software | 28 | 12 | 2 | 7 | 1 | 0 | 2 | 0 | 4 | 0 | 0 | 3 |
| storage | 25 | 5 | 0 | 10 | 1 | 0 | 5 | 0 | 4 | 0 | 0 | 4 |
| transistors | 23 | 8 | 3 | 7 | 0 | 0 | 1 | 0 | 3 | 1 | 0 | 3 |
| **total** | 423 | 106 | 26 | 168 | 29 | 11 | 24 | 18 | 28 | 8 | 5 | 50 |

414 rows were received in thirteen families. 8 left the table they came in; the originals are kept whole in
`matrices/documented_failures_moved_out.csv`. Six of them now sit in the software table, two in no table.
Two rows were split on 2026-12-30, because one drawing held two failures: CAP-049 out of CAP-022, ELM-033 out of ELM-027.
Security (7 rows) and loops (6 rows) are separate DRAFTS by Claude, not received from anyone.

Companion files, one row per case: `documented_failures_checks.csv` (was the report read, does the row hold) and
`documented_failures_autopsy.csv` (what failed first, what it hurt). Every cell changed on 2026-12-24, and the rows changed since: `documented_failures_changes.md`.

Cross-file note: power-diode rows sit in the power-components file (PWR-024 to PWR-038);
power-transformer rows sit there too and overlap the inductor family's transformer spec;
photodiode rows sit in the diodes file; RTD rows sit in the sensors file.

Known gaps: CSB rows: PWR-013 Arkema, SEN-034, SEN-035, SW-024, SW-025, SW-026; OSHA rows only in capacitors, power components and robotics;
no systematic FAA SDR query; no repurposed-part incident.
