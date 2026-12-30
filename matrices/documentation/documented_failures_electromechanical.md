# Documented electromechanical failures — family 9

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: ninth family, same method as the earlier files. Written 2026-12-25 (UTC). 32 rows.

Files: `documented_failures_electromechanical.csv` (32 rows) and this note.
Suggested placement: `matrices/documented_failures_electromechanical.csv` and
`matrices/documentation/documented_failures_electromechanical.md`.

Family: the four electromechanical specs in `components/electromechanical/`
(motors, relays, solenoids, switches). Same columns and evidence labels.

## Counts (computed from the 32 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 16 · CAUSE 11 · POSSIBLE CAUSE 3 · FAILURE FOUND 2.

By conditions: named 14 · VOID 6 · NOT TIED 5 · NOT READ 4 · VOID behind a state 3.

By source: NTSB 12 · NRC LER 8 · NHTSA 6 · AAIB 1 · ATSB 1 · Engineering Failure Analysis (journal) 1 · NHTSA TSB 1 · NRC 30-day report 1 · Technical Safety BC 1.

By group: relay 18 · solenoid 7 · motor / generator 5 · switch / contactor 2.

By check: CONFIRMED 17 · CORRECTED 9 · NOT REACHED 4 · COPY ONLY 1 · PARTLY 1.

## Failure modes seen (DERIVED)

Relays
- contact tarnish / high resistance -> reactor trip (NRC LER 87-012-00, 98-006-00, 97-025-00, 97-021-00)
- contacts failed to close or open (NRC LER 88-014-00, 79-002)
- dirty test-switch contacts (NRC LER 87-008-00)
- mechanical friction in relay mechanism (NRC LER 84-009-00)
- relay time lag / stuck closed (NTSB IAD01IA009, SEA03FA147)
- relay spring fatigue (NTSB LAX85IA040)
- eroded relay contacts (NTSB CHI08IA292)
- broken contact post (AAIB G-EZYN)
- contact spring deformation from heat (NHTSA 14V-530)
- relay chattering -> stuck ON (NHTSA 21V-020)
- relay outside temperature range (NHTSA 20V-013)
- solder connection at relay (NHTSA TSB MC-10160679)
- trapped relay control wire (NHTSA 23V-828)

Motors / generators
- bearing failure -> binding / seizing -> smoke or fire (NTSB CHI96IA170, DEN08IA022, FTW95IA064)
- bearing electrical discharge damage (NTSB LAX07TA277)
- uncontained generator rotor failure (NTSB ENG17IA017)

Solenoids
- valve jammed with debris (ELM-027); its coil failed electrically, reason not stated (ELM-033; both NTSB MAB-15/25)
- wrong solenoid type -> overheating and fatigue (ATSB MO-2022-001)
- damaged O-ring -> ammonia release (TSBC)
- short between coils (NTSB IAD01IA019)
- valve mounted so debris fell into the poppet cylinder (NRC 30-day report)
- contaminant particle -> valve seat erosion (journal)

Switches / contactors
- contact switch opens unexpectedly -> loss of drive power (NHTSA 23V-110)
- pressure switch molding fracture (NHTSA 20V-457)

## Moved out

ELM-026, a helicopter drive clutch, is in `matrices/documented_failures_moved_out.csv`. It has no
electrical part.

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No motor failure case from NRC or BSEE this pass (only NTSB).
- No row found where a *repurposed* electromechanical part caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Contact welding under high inrush current (from the repo's relay spec; ELM-001, 002 and 015 stuck closed, but none of those reports says welded).
2. Withdrawn as an inference, there is a named case: a 24 V DC solenoid on a 230 V AC supply (ELM-028).
3. Brush wear / commutator damage in brushed DC motors (from the repo's motor spec; no incident found).
4. Withdrawn as an inference, there are named cases: a valve jammed with debris (ELM-027) and debris in the
   poppet cylinder (ELM-031). Both are the valve or poppet; no report says plunger.
5. Withdrawn as an inference, there is a named case (ELM-003).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: ELM-004, ELM-022, ELM-024, ELM-032.
- Read only in part, or only as a copy or abstract: ELM-002, ELM-009.
