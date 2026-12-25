# Documented robotics failures — family 13

Status: thirteenth family, same method as the earlier files. Written 2026-12-25 (UTC). 36 rows.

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

## Counts (DERIVED from the 36 CSV rows)

By evidence: FAILURE FOUND 27 · ALLEGED 9.

By robot class: industrial robot 20 · autonomous / driver-assistance vehicle 6 ·
delivery robot 4 · humanoid 2 · security 2 · social 1 · surgical 1.

By source: OSHA accident search 19 · AIID 8 · Robo Incidents 5 ·
Failure-First 2 · NHTSA SGO 2.

## Evidence labels used here

- FAILURE FOUND — the incident is recorded by a regulator or a curated register
- ALLEGED — the record is an allegation/report (AIID entries; Failure-First
  catalogue entries), not an established finding
- No CAUSE rows: no investigation found for these incidents in the sources pulled.

## Failure modes seen (DERIVED)

- struck-or-crushed — industrial robot fatalities (OSHA, 19 rows; Robo Incidents)
- collision — robotaxi, delivery robot (AIID, Robo Incidents, SGO, Failure-First)
- improper-maneuver — robotaxi on a pedestrian path; delivery robot on red
- malfunction — delivery robot stuck on tracks; security robot ignoring its button
- fall-or-crash — security robot in a fountain
- unexpected-motion — humanoid robots (two Unitree G1 incidents)
- surgical-injury — surgical robot malfunction study (8,061 reports)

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
