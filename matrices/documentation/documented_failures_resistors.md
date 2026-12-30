# Documented resistor failures — family 3

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: third family, same method as `documented_failures_capacitors.md`.
Written 2026-12-25 (UTC). 29 rows.

Files: `documented_failures_resistors.csv` (29 rows) and this note.
Suggested placement: `matrices/documented_failures_resistors.csv` and
`matrices/documentation/documented_failures_resistors.md`.

Family: the five resistor specs in `components/resistors/` (carbon film, metal
film, potentiometers, thermistors, wire wound). Same columns and evidence
labels as the other two files.

## Counts (computed from the 29 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 10 · FAILED HERE 10 · FAILURE FOUND 4 · CONTEXT 2 · DEFECT ONLY 1 · HAZARD 1 · POSSIBLE CAUSE 1.

By conditions: named 12 · VOID 10 · NOT TIED 3 · VOID behind a state 3 · NOT READ 1.

By source: NRC LER 8 · NTSB 7 · NASA NTRS 2 · NRC Special Report 2 · AAIB 1 · BSEE 1 · DOE ORPS (OSTI) 1 · ICIJ Medical Devices Database 1 · NASA LLIS 1 · NRC Part 21 1 · NRC RO 1 · NRC technical review 1 · OSHRC 1 · Technical Safety BC 1.

By group: film / general resistor 14 · potentiometer 8 · thermistor 3 · resistor bank 2 · wire-wound resistor 2.

By check: CONFIRMED 16 · CORRECTED 11 · COPY ONLY 1 · NOT REACHED 1.

## Failure modes seen (DERIVED)

Film / general resistors
- overheated resistor -> fire / fault in a control panel -> reactor trip (NRC LER 85-035-00)
- failed resistor -> controller output wrong -> scram (NRC LER 87-037-00, 95-017-00, 87-020-01)
- resistor inside a relay fails -> trip (NRC LER 87-011-00)
- overpowered lamp-socket resistor shorts -> relay energised -> trip (NRC LER 86-040-01)
- resistor contacts a live lug -> arcing (NTSB CHI08IA085)
- resistor melts under continuous operation -> fire (NTSB FTW98TA051)
- resistor open -> pump inoperative (NTSB WPR13LA147)
- resistor sulphuration damage (NTSB ENG22LA004)
- wire-wound resistor overheats after a capacitor short -> open flame (NTSB WPR20FA051)
- resistor overheats from a cable short -> fire (DOE ORPS 1991)
- braking resistor bank overheats -> fire (TSBC 2020)
- hollow-core resistor coronal arcing in vacuum (NASA LLIS 2496)
- ESD damage -> open circuit in thin film resistor (NASA 19990024886)

Potentiometers
- insulation breakdown -> erratic signal -> loss of engine power (NTSB FTW03FA118)
- wiper wire fatigue fracture -> open circuit -> fuel gauge over-read (NTSB ERA20LA297)
- oxidation / corrosion on potentiometer -> erratic readings (NRC Special Report 1998, 95-04)
- shifted slide wire -> valve fails to open (NRC RO 73-0904)
- MOP failed diodes -> DC fuses blown -> DG failure (NRC LER 78-061)
- defective MOP cam arrangement (NRC Part 21 2017)
- wire-wound potentiometer failures in unmoved DC circuits (NRC technical review)

Thermistors
- latent T1 thermistor fault -> spurious cargo smoke warnings -> evacuation injuries (AAIB 1/2014)
- NTC thermistor R56 overheating -> compressor inoperable (ICIJ medical device database)
- thermistor short from solder reflow caused by overheating (NASA 20080039657)

## Gaps

- **CSB**: no row. No CSB investigation found where a resistor is the cause.
- **OSHA**: no accident search row found for a resistor failure; one OSHRC
  decision (unguarded crane resistor banks) is included as HAZARD.
- **No FAA SDR query** (same gap as the other files).
- RTD (resistance temperature detector) failures were found in NRC LERs but are
  a different component from a thermistor and are left out of this file.
- 29 rows is fewer than the capacitor (48) and power-component (57) files; the
  resistor is rarely named as the cause in the databases searched.
- No row found where a *repurposed* resistor caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Resistor over-dissipation -> open or charred body (basis: NRC LER 85-035-00, NTSB FTW98TA051).
2. Wire-wound resistor arc after element opens (basis: NTSB WPR20FA051, SLAC 1991).
3. Potentiometer wiper wear / oxidation -> noisy or open wiper (basis: NRC Special Reports, NTSB ERA20LA297).
4. Thermistor drift -> false temperature reading (basis: AAIB 1/2014).
5. Resistor bank overheating when its control switch fails closed (basis: TSBC 2020).
6. ESD damage to thin film resistors (basis: NASA 19990024886).

## How to extend to the next family

Same four steps as before: list subtypes from `components/<family>/`, query the
databases, one row per incident with an evidence label and a quoted phrase,
recount with a script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: RES-013.
- Read only in part, or only as a copy or abstract: RES-026.
