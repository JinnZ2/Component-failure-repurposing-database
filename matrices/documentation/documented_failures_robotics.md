# Documented robotics failures — family 13

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: thirteenth family, same method as the earlier files. Written 2026-12-25 (UTC). 36 rows then, 38 now.

Files: `documented_failures_robotics.csv` (36 rows) and this note.
Suggested placement: `matrices/documented_failures_robotics.csv` and
`matrices/documentation/documented_failures_robotics.md`.

Family: robotics — incidents where the robot is the unit that failed. Same 11
columns, but the `subtype` axis is robot class, not component (industrial,
delivery, humanoid, security, surgical, social, autonomous vehicle).

## Sources used

- OSHA accident search, keyword "Robot" — 19 fatal accident summaries (2004-2024)
- Robo Incidents (CC BY 4.0) — 5 records
- AI Incident Database (AIID) — 8 records
- Failure-First Embodied AI Incident Catalogue — 2 records
- NHTSA Standing General Order 2021-01 ADS incident reports (CSV) — 2 records

## Counts (computed from the 38 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 19 · ALLEGED 11 · CLEARED 3 · CAUSE 2 · CONTEXT 1 · FAILURE FOUND 1 · STUDY 1.

By conditions: named 13 · NOT READ 12 · VOID 8 · NOT TIED 4 · VOID behind a state 1.

By source: OSHA accident search 19 · AI Incident Database 10 · Robo Incidents 5 · Failure-First catalogue 2 · NHTSA SGO 2021-01 2.

By group: industrial robot 22 · vehicle on the road 6 · delivery robot 4 · humanoid robot 2 · other robot 2 · security robot 2.

By check: CONFIRMED 13 · CORRECTED 12 · NOT REACHED 12 · PARTLY 1.

## Evidence labels used here

- FAILED HERE — the page names the motion that hurt someone and nothing that set it going, or nobody opened the page
- ALLEGED — the record is an allegation/report (AIID entries; Failure-First
  catalogue entries), not an established finding
- CAUSE stands on two rows (ROB-001, ROB-004): the page says what set the motion going. It does not say the robot was faulty.
- CLEARED (added by Claude) — by the source, the robot was struck or the other vehicle was at fault

## Failure modes seen (DERIVED)

- struck-or-crushed — industrial robot fatalities (OSHA, 19 rows; in one of them the robot arm was out of order and
  a mold press closed; Robo Incidents)
- collision — robotaxi, delivery robot (AIID, Robo Incidents, SGO, Failure-First)
- improper-maneuver — robotaxi on a pedestrian path; delivery robot on red
- malfunction — delivery robot stuck on tracks; security robot ignoring its button
- fall-or-crash — security robot in a fountain
- unexpected-motion — humanoid robots (two Unitree G1 incidents)
- surgical-injury — surgical robot malfunction study (8,061 reports)

## What reading the pages showed (Claude, 2026-12-24)

38 rows: 36 in the received table and two more the owner sent after it, both from India (ROB-037, ROB-038).

`robot_state` is an extra column (PROPOSED): what the robot was doing. ON ITS PROGRAM, STARTED BY ANOTHER PERSON,
SET OFF BY A SENSOR, MOVED BY ITSELF, STOPPED, WAS HIT, OUT OF ORDER, or VOID.

- Of the seven worker deaths read at OSHA, none is a robot that broke and struck someone. In six it did what it was built to do with a
  person where none was expected. In the seventh its arm was out of order, so the worker did its job by hand and a press closed (ROB-003).
- In at least six of the seven the person was there to help the line: cleaning, repairing, greasing, loading, clearing a jam,
  taking parts out by hand.
- Seven quoted phrases name no robot. Four of those were read: two are gantry robots, one is a robotic palletizer cell, one is ROB-003.
  ROB-009, ROB-013 and ROB-016 are not read, so whether a robot was there is open.
- ROB-023, ROB-035 and ROB-036 are CLEARED: another vehicle struck a robot car that was turning correctly or standing still.
- ROB-032 was dated wrong, and its sources do not agree on whose robot it was.
- 12 OSHA pages are not read. The site turned two away because it asks not to be read by machine, so the other ten were not asked for.
  Seven were read in a stored copy before that.
- The name of a person who died stood in one quote. It is replaced by [worker], and that row is not in the as-received commit.

## Gaps

- No official global robot incident database exists; the records are compilations.
- The records are not a census: they are the incidents that happened to be
  documented. Counts are not rates.
- No component-level attribution in these sources (the component families'
  files remain the place for that).
- FAA drone incident data (FAA, ASRS) and FDA MAUDE (surgical robots) were not
  pulled this pass.
- OSHA rows use the search-result summary text; the full narrative is at the
  detail URL in the `url` column.
- NHTSA SGO rows are operator-reported, not verified by NHTSA.
- No row found where a *repurposed* robot part caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. End-effector / gripper failure (from the repo's spec; no incident found).
2. Localisation failure / lost position (basis: delivery robot stuck on tracks).
3. Battery / power failure in a mobile robot (from the repo's spec; no incident found).
4. Human-robot handover confusion (from the repo's spec; no incident found).

## How to extend

Same four steps: list subtypes, query the sources, one row per incident with an
evidence label and a quoted phrase, recount with a script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: ROB-007, ROB-009, ROB-010, ROB-011, ROB-012, ROB-013, ROB-014, ROB-015, ROB-016, ROB-017, ROB-018, ROB-019.
- Read only in part, or only as a copy or abstract: ROB-028.
