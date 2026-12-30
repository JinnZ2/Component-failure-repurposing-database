# Documented transistor failures — family 5

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: fifth family, same method as the earlier files. Written 2026-12-25 (UTC). 23 rows.

Files: `documented_failures_transistors.csv` (23 rows) and this note.
Suggested placement: `matrices/documented_failures_transistors.csv` and
`matrices/documentation/documented_failures_transistors.md`.

Family: the five transistor specs in `components/transistors/` (BJT, MOSFET,
power, RF, switching). Same columns and evidence labels.

## Counts (computed from the 23 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 8 · FAILED HERE 7 · POSSIBLE CAUSE 3 · STUDY 3 · CONTEXT 1 · DEFECT ONLY 1.

By conditions: named 13 · VOID 4 · NOT READ 3 · NOT TIED 3.

By source: NHTSA 5 · NRC LER 4 · NTSB 3 · BSEE 1 · Fraunhofer (public report) 1 · Manufacturer investigation report 1 · NASA (lesson learned) 1 · NASA / IEEE (NSREC) 1 · NASA LLIS 1 · NASA NEPP 1 · NASA NESC tech bulletin 1 · NASA NTRS 1 · NTSB safety recommendation 1 · Wind farm accident investigation (CN) 1.

By group: transistor (not further stated) 8 · IGBT 7 · MOSFET 6 · BJT 1 · SCR / thyristor 1.

By check: CONFIRMED 11 · CORRECTED 7 · NOT REACHED 3 · COPY ONLY 1 · PARTLY 1.

## Failure modes seen (DERIVED)

MOSFET / power MOSFET
- short circuit gate-source-drain -> converter inoperable (NTSB CEN12FA091)
- thermal instability at low gate voltage -> thermal runaway (NASA NESC TB 10-01)
- radiation threshold-voltage shift -> stays on at zero gate (NASA Europa Clipper)
- single-event gate rupture (NASA/IEEE 1996)
- gate drive circuit JFET open -> MOSFETs slow to turn off (NASA NEPP)
- MOSFET short -> battery fire (King Song EUC, manufacturer report)

IGBT
- high-load damage in inverter IPM (NHTSA 11V-342)
- IGBT damage -> hybrid shutdown (NHTSA 14V-053)
- parallel-circuit imbalance -> solder degradation (NHTSA 13V-396)
- solder voids -> heat dissipation loss (NHTSA 15V-449)
- software-induced thermal stress (NHTSA 18V-684)
- wind-turbine converter thermal cycling (Fraunhofer)
- internal overcurrent -> IGBT explosion -> nacelle fire (China wind farm, 2020)

BJT / unspecified transistor
- open transistor Q24 in anti-skid unit (NTSB ATL95IA043)
- transistor in a temperature sensor unit, melted in a crash into power lines (NTSB DEN99FA004)
- working transistors oscillating and mimicking a real signal; none failed (NTSB R-09-23)
- failed transistor in lead-lag amplifier -> spurious trip (NRC LER 88-001-01)
- aging regulating transistors -> power supply failure -> trip (NRC LER 89-006-00)
- defective transistors on card CI-242 (NRC LER 80-049)
- failed transistor on feedwater controller card -> trip (NRC LER 85-067-00)
- JANS 2N2222 BJT corrosion from laser-etched hole (NASA LLIS 30702)
- BJT gain loss from neutron irradiation (NASA NTRS 19900015962)

SCR (thyristor)
- buss insulator failure in an SCR cabinet -> arc flash fire (BSEE Perdido, 2024)

## Why three software rows are here

TRN-012, TRN-013 and TRN-020 stay. In each, a public report says software or firmware
drove a real part to damage. The rows say what the part was told to do. They hold no
code, no versions and nothing on how to repeat it. Software faults with no damaged part
stay out.

The five Toyota rows are two histories: TRN-009 with TRN-011, and TRN-010 with TRN-012
and TRN-013.

## Gaps

- **CSB**: no row.
- **OSHA**: no accident-search row for a transistor.
- No FAA SDR row for this family.
- No RF transistor incident found in any database.
- No NTSB aviation case where a transistor was the probable cause; the three
  NTSB rows are component-failure findings, and one row is an NTSB recommendation letter.
- No row found where a *repurposed* transistor caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. MOSFET gate-oxide breakdown from overvoltage (basis withdrawn: one source is heavy-ion damage and the other is thermal runaway, not overvoltage).
2. IGBT bond-wire lift-off under thermal cycling (basis: Fraunhofer 2012).
3. BJT gain degradation from aging / radiation (basis: NASA NTRS 19900015962, NRC LER 89-006-00).
4. Transistor leakage causing bias shift in an amplifier (basis: NRC LER 89-006-00, which reports the leakage; 88-001-01 does not).
5. IGBT solder voiding from software-driven thermal stress (basis: NHTSA 15V-449, 18V-684).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: TRN-019, TRN-021, TRN-022.
- Read only in part, or only as a copy or abstract: TRN-016, TRN-020.
