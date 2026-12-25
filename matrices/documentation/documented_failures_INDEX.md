# Documented failures: index of the 11 family files

This is the corrected copy. The index as received is an earlier commit in the history of this path.
The counts are of the corrected tables. `tools/check_documented_failures.py` compares them with the files.

Same columns in every table: case_id, subtype, failure_mode, event_summary, source, report_id,
year, country, evidence, report_phrase, url

Evidence labels:

- **CAUSE**: the report names the part itself as a cause.
- **FAILURE FOUND**: the failure is recorded, the part is not named as the cause.
- **CONTEXT**: examined, not attributed.
- **HAZARD**: stored energy or exposure.
- **CLEARED** — the report was read and the part named in the row did not fail.
- **DEFECT ONLY** (added by Claude, PROPOSED) — a part was faulty, or could be, or misbehaved, and the report records no failure of it.
- **STUDY** (added by Claude, PROPOSED) — a survey, a set of laboratory tests or a general lesson, not one event.

Rule used for CAUSE in every table: the report's probable cause or a finding names the part itself as a cause. If it names only the unit around the part, calls the part a factor, or only suspects it, the label is FAILURE FOUND.

| family | rows | CAUSE | FAILURE FOUND | CONTEXT | HAZARD | STUDY | DEFECT ONLY | CLEARED | report not reached |
|---|---|---|---|---|---|---|---|---|---|
| capacitors | 48 | 25 | 10 | 2 | 8 | 0 | 2 | 1 | 7 |
| connectors | 31 | 19 | 6 | 1 | 0 | 4 | 1 | 0 | 2 |
| diodes | 28 | 21 | 3 | 2 | 0 | 1 | 1 | 0 | 4 |
| electromechanical | 31 | 28 | 3 | 0 | 0 | 0 | 0 | 0 | 4 |
| inductors | 16 | 10 | 4 | 1 | 0 | 1 | 0 | 0 | 2 |
| integrated_circuits | 17 | 10 | 2 | 0 | 0 | 5 | 0 | 0 | 2 |
| power_components | 57 | 37 | 7 | 3 | 9 | 0 | 0 | 1 | 6 |
| resistors | 29 | 19 | 6 | 2 | 1 | 0 | 1 | 0 | 1 |
| sensors | 37 | 18 | 10 | 3 | 0 | 5 | 1 | 0 | 1 |
| storage | 25 | 9 | 7 | 5 | 0 | 4 | 0 | 0 | 4 |
| transistors | 23 | 14 | 4 | 1 | 0 | 3 | 1 | 0 | 3 |
| **total** | 342 | 210 | 62 | 20 | 18 | 23 | 7 | 2 | 36 |

350 rows were received. 8 moved out, kept whole in `matrices/documented_failures_moved_out.csv`.

Companion files, one row per case: `documented_failures_checks.csv` (was the report read, does the row hold) and
`documented_failures_autopsy.csv` (what failed first, what it hurt). Every changed cell: `documented_failures_changes.md`.

Cross-file note: power-diode rows sit in the power-components file (PWR-024 to PWR-038);
power-transformer rows sit there too and overlap the inductor family's transformer spec;
photodiode rows sit in the diodes file; RTD rows sit in the sensors file.

Known gaps: three CSB rows only (PWR-013 Arkema, SEN-034, SEN-035); OSHA rows only in capacitors and power components;
no systematic FAA SDR query; no repurposed-part incident.
