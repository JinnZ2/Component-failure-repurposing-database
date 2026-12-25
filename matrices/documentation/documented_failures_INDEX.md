# Documented failures: index of the 15 family files

This is the corrected copy. The index as received is an earlier commit in the history of this path.
The counts are of the corrected tables. `tools/check_documented_failures.py` compares them with the files.

Same columns in every table: case_id, subtype, failure_mode, event_summary, source, report_id,
year, country, evidence, report_phrase, url, then three added on 2026-12-24:
evidence_as_received, conditions, conditions_source. Software and security add damage_reached,
robotics adds robot_state, loops adds sense, compare, act, delay, also_in_loop, any_part_failed.

Evidence labels:

- **CAUSE**: the report names the part itself as a cause and names what led to it.
- **FAILURE FOUND**: the failure is recorded, the part is not named as the cause.
- **CONTEXT**: examined, not attributed.
- **HAZARD**: stored energy or exposure.
- **ALLEGED**: a press report or a register entry; no finding.
- **FAILED HERE** (the owner's rule, 2026-12-24) — the report puts the failure at this part and does not say what led to it, or nobody has read the report yet.
- **CLEARED** — the report was read and the part or robot named in the row did not fail.
- **DEFECT ONLY** (added by Claude, PROPOSED) — a part was faulty, or could be, or misbehaved, and the report records no failure of it.
- **STUDY** (added by Claude, PROPOSED) — a survey, a set of laboratory tests or a general lesson, not one event.

Rule used for CAUSE in every table: the report's probable cause or a finding names the part itself as a cause, and the report names what led to it. If the report names only the unit around the part, calls the part a factor, or only suspects it, the label is FAILURE FOUND. If it names the part and no condition, the label is FAILED HERE.

## The conditions rule

Blaming a part without the conditions that led to it is negligence in reasoning. So every row has three more columns:

- `conditions`: what led to it, from the report only, each opened by its kind: load, heat, water, age, install, input, make, upkeep, dirt, radiation, or guard (what should have stopped it).
- `conditions_source`: how much was read to find it.
- `evidence_as_received`: the label before this rule and before the corrections.

A cell can also say:

- **VOID**: the report, or the part of it that could be read, names no condition.
- **NOT READ**: nobody could open the report. That is not the same as a report that names none.
- **NOT TIED**: the report states a circumstance and does not tie it to the failure.

With VOID, NOT READ or NOT TIED a row cannot say CAUSE. Wear, tarnish or a crack inside the part is how it failed, not what led to it, so it does not count as a condition. No condition is guessed from the part type. The chain stops where the report stops.

VOID on a row read by excerpt is weaker than VOID on a whole report. `conditions_source` says which it is.

What became of the rows that came in as CAUSE:

| now | rows |
|---|---|
| CAUSE | 137 |
| FAILED HERE VOID | 77 |
| FAILURE FOUND | 34 |
| FAILED HERE NOT READ | 9 |
| FAILED HERE NOT TIED | 6 |
| CONTEXT | 3 |
| DEFECT ONLY | 3 |
| CLEARED | 1 |
| STUDY | 1 |
| **came in as CAUSE** | 271 |

6 more rows say CAUSE that came in under another label.

11 CAUSE rows name only what should have stopped it (guard), not what started it. 8 CAUSE rows rest on the phrase already quoted in the table, because the report itself did not open. Both are weaker footing.

| family | rows | CAUSE | FAILED HERE | FAILURE FOUND | ALLEGED | CONTEXT | HAZARD | STUDY | DEFECT ONLY | CLEARED | report not reached |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacitors | 48 | 15 | 9 | 11 | 0 | 2 | 8 | 0 | 2 | 1 | 7 |
| connectors | 31 | 17 | 2 | 6 | 0 | 1 | 0 | 4 | 1 | 0 | 2 |
| diodes | 28 | 9 | 12 | 3 | 0 | 2 | 0 | 1 | 1 | 0 | 4 |
| electromechanical | 31 | 16 | 12 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| inductors | 16 | 7 | 3 | 4 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| integrated_circuits | 17 | 5 | 5 | 2 | 0 | 0 | 0 | 5 | 0 | 0 | 2 |
| loops_DRAFT | 6 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| power_components | 57 | 15 | 22 | 7 | 0 | 3 | 9 | 0 | 0 | 1 | 6 |
| resistors | 29 | 10 | 9 | 6 | 0 | 2 | 1 | 0 | 1 | 0 | 1 |
| robotics | 38 | 0 | 0 | 22 | 11 | 1 | 0 | 1 | 0 | 3 | 12 |
| security_DRAFT | 7 | 4 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| sensors | 37 | 10 | 8 | 10 | 0 | 3 | 0 | 5 | 1 | 0 | 1 |
| software | 28 | 15 | 4 | 3 | 0 | 2 | 0 | 4 | 0 | 0 | 3 |
| storage | 25 | 4 | 5 | 7 | 0 | 5 | 0 | 4 | 0 | 0 | 4 |
| transistors | 23 | 11 | 3 | 4 | 0 | 1 | 0 | 3 | 1 | 0 | 3 |
| **total** | 421 | 143 | 94 | 90 | 11 | 24 | 18 | 28 | 8 | 5 | 51 |

414 rows were received in thirteen families. 8 left the table they came in; the originals are kept whole in
`matrices/documented_failures_moved_out.csv`. Six of them now sit in the software table, two in no table.
Security (7 rows) and loops (6 rows) are separate DRAFTS by Claude, not received from anyone.

Companion files, one row per case: `documented_failures_checks.csv` (was the report read, does the row hold) and
`documented_failures_autopsy.csv` (what failed first, what it hurt). Every changed cell: `documented_failures_changes.md`.

Cross-file note: power-diode rows sit in the power-components file (PWR-024 to PWR-038);
power-transformer rows sit there too and overlap the inductor family's transformer spec;
photodiode rows sit in the diodes file; RTD rows sit in the sensors file.

Known gaps: CSB rows: PWR-013 Arkema, SEN-034, SEN-035, SW-024, SW-025, SW-026; OSHA rows only in capacitors, power components and robotics;
no systematic FAA SDR query; no repurposed-part incident.
