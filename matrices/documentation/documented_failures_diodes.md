# Documented diode failures — family 4

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: fourth family, same method as the earlier files. Written 2026-12-25 (UTC). 28 rows.

Files: `documented_failures_diodes.csv` (28 rows) and this note.
Suggested placement: `matrices/documented_failures_diodes.csv` and
`matrices/documentation/documented_failures_diodes.md`.

Family: the five diode specs in `components/diodes/` (silicon, zener, Schottky,
LED, photodiode). Same columns and evidence labels.

## Overlap note

`documented_failures_power_components.csv` already holds 15 power-diode /
rectifier rows (PWR-024 to PWR-038: alternator diodes, inverter diodes, SCRs).
This file adds zener, signal / suppression, LED / laser and photodiode rows, plus
a few rectifier rows. Three rows are the same reports as rows in the power file:
DIO-014 = PWR-024, DIO-015 = PWR-025, DIO-016 = PWR-026. Count them once. Read the two files together for the whole diode picture.

## Counts (computed from the 28 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 17 · CAUSE 6 · CONTEXT 2 · DEFECT ONLY 1 · FAILURE FOUND 1 · STUDY 1.

By conditions: named 11 · VOID 9 · NOT READ 7 · NOT TIED 1.

By source: NRC LER 8 · NTSB 7 · NASA LLIS 2 · NASA NTRS 2 · NHTSA 2 · BEA 1 · Bell Labs (industry) 1 · Conference paper in NRC files (Oconee) 1 · DOE / Sandia (OSTI) 1 · FAA SDR 1 · NASA GRC (AIAA) 1 · NASA NEPP 1.

By group: signal / rectifier / other diode 11 · zener diode 9 · photodiode 4 · LED / laser diode 3 · Schottky diode 1.

By check: CONFIRMED 13 · CORRECTED 9 · NOT REACHED 4 · COPY ONLY 2.

## Failure modes seen (DERIVED)

Zener diodes (NRC LERs)
- failed zener -> channel / monitor inoperative (81-047, 83-024, 83-012, 82-040)
- zener short -> relay / inverter failure -> bus loss or trip (84-010, 78-012, 80-014)
- zener diodes conducting as built when a battery charger failed high; no diode failed (Oconee 1992)

Signal / suppression diodes (NTSB, FAA SDR, BEA)
- shorted suppression diode -> PCDU failure (NYC03FA067)
- defective diode -> intermittent loss of actuator motor power (CHI96IA109)
- shorted GCU blocking diode -> total electrical loss (MIA99IA046); a failed generator wire lug shorted diode CR17 -> overvoltage (MIA98IA100)
- shorted diode inside a transformer -> overheat, smoke (MIA92LA167)
- open circuit from a failed solder joint (WPR16LA127)
- mechanical diode failure -> unprotected short (FAA SDR 2010FA0001125)
- diode cooler insulation failure -> short -> fire (BEA HB-PNP 2020)

LED / laser diodes
- burnt Schottky diodes (not LEDs) in LED driver modules -> lighting loss (NHTSA 25V-519)
- contaminated LED chip -> lighting loss (NHTSA 26V-606)
- indium gasket short in a laser diode pump array (NASA LLIS 0989)
- ISS BCDU power rectifier quad diode module short from silver dendrites (NASA NEPP 2021)
- NEXT-C PPU rectifier diode thermal runaway (NASA GRC, 2018)
- laser diode bar array indium creep -> short / wire bond failure (NASA NTRS 20060013395)

Photodiodes
- broken wedge bond -> open circuit (Sandia, 1989)
- photodiode detector assembly lost to a tantalum capacitor fitted backwards, as drawn (NASA LLIS 1840)
- silicon PIN photodiode displacement damage (NASA 20120015048)
- APD water-vapour corrosion -> short (Bell Labs, 2001)

## Gaps

- **CSB**: no row — no CSB investigation found where a diode is the cause.
- **OSHA**: no accident-search row for a diode.
- One FAA SDR row was found (2010FA0001125) — the SDR database was not
  systematically queried (same gap as the earlier files).
- No photodiode incident found in a transport or nuclear database; photodiode
  rows are NASA / DOE / industry only.
- No LED traffic-signal failure case from a public investigation database;
  the LED traffic-signal literature (NCHRP Synthesis 387, FRA evaluation) is
  study material, not incident rows, and is left out.
- No row found where a *repurposed* diode caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Zener diode short under transient over-voltage (basis: NRC LER 78-012; Oconee 1992 removed, no diode failed there).
2. Suppression diode short -> upstream card damage (basis: NYC03FA067).
3. Diode open from a solder-joint fatigue failure (basis: WPR16LA127).
4. LED driver Schottky diode burnout from a supplier quality defect (basis: NHTSA 25V-519).
5. Laser diode facet damage / thermal runaway under high temperature (basis: NASA GRC NEXT-C).
6. Photodiode dark-current increase from package contamination (basis: Bell Labs 2001, NASA VIIRS).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: DIO-022, DIO-023, DIO-025, DIO-028.
- Read only in part, or only as a copy or abstract: DIO-012, DIO-017.
