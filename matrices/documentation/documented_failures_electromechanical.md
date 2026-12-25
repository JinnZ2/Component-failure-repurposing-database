# Documented electromechanical failures — family 9

Status: ninth family, same method as the earlier files. Written 2026-12-25 (UTC). 32 rows.

Files: `documented_failures_electromechanical.csv` (32 rows) and this note.
Suggested placement: `matrices/documented_failures_electromechanical.csv` and
`matrices/documentation/documented_failures_electromechanical.md`.

Family: the four electromechanical specs in `components/electromechanical/`
(motors, relays, solenoids, switches). Same columns and evidence labels.

## Counts (DERIVED from the 32 CSV rows)

By evidence: CAUSE 31 · FAILURE FOUND 1.

By subtype group: relay 18 · motor / generator 6 · solenoid 6 ·
switch / contactor 2.

By source: NTSB 12 · NRC LER 8 · NHTSA 6 · AAIB 1 · NHTSA TSB 1 · ATSB 1 ·
Technical Safety BC 1 · NRC 30-day report 1 · Engineering Failure Analysis
(journal) 1.

## Failure modes seen (DERIVED)

Relays
- contact tarnish / high resistance -> reactor trip (NRC LER 87-012-00, 98-003-00, 97-025-00, 97-021-00)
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
- bearing failure -> binding / seizing -> smoke or fire (NTSB CHI96IA170, DEN08IA022, FTW95IA064, WPR20LA228)
- bearing electrical discharge damage (NTSB LAX07TA277)
- uncontained generator rotor failure (NTSB ENG17IA017)

Solenoids
- valve jammed with debris; coil failed electrically (NTSB MAB-15/25)
- wrong solenoid type -> overheating and fatigue (ATSB MO-2022-001)
- damaged O-ring -> ammonia release (TSBC)
- short between coils (NTSB IAD01IA019)
- debris in poppet cylinder (NRC 30-day report)
- contaminant particle -> valve seat erosion (journal)

Switches / contactors
- contact switch opens unexpectedly -> loss of drive power (NHTSA 23V-110)
- pressure switch molding fracture (NHTSA 20V-457)

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No motor failure case from NRC or BSEE this pass (only NTSB).
- No row found where a *repurposed* electromechanical part caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Contact welding under high inrush current (from the repo's relay spec; no incident found).
2. Coil burnout from over-voltage (from the repo's solenoid spec; no incident found).
3. Brush wear / commutator damage in brushed DC motors (from the repo's motor spec; no incident found).
4. Plunger stuck (mechanical jam) in a solenoid (from the repo's spec; no incident found).
5. Spring fatigue in a relay (basis: NTSB LAX85IA040).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
