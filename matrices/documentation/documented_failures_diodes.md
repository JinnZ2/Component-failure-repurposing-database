# Documented diode failures — family 4

Status: fourth family, same method as the earlier files. Written 2026-12-25 (UTC). 28 rows.

Files: `documented_failures_diodes.csv` (28 rows) and this note.
Suggested placement: `matrices/documented_failures_diodes.csv` and
`matrices/documentation/documented_failures_diodes.md`.

Family: the five diode specs in `components/diodes/` (silicon, zener, Schottky,
LED, photodiode). Same columns and evidence labels.

## Overlap note

`documented_failures_power_components.csv` already holds 15 power-diode /
rectifier rows (PWR-024 to PWR-038: alternator diodes, inverter diodes, SCRs).
This file holds the diode-family rows not already there: zener, signal /
suppression, LED / laser, photodiode, plus a few rectifier rows that were not
in the power file (NYC03FA067, CHI96IA109, MIA99IA046, MIA98IA100, FAA SDR,
BEA PA28). Read the two files together for the whole diode picture.

## Counts (DERIVED from the 28 CSV rows)

By evidence: CAUSE 25 · FAILURE FOUND 2 · CONTEXT 1.

By subtype group: signal / rectifier / other diode 12 · zener diode 8 ·
LED / laser diode 4 · photodiode 4.

By source: NRC LER 8 · NTSB 7 · NHTSA 2 · NASA LLIS 2 · NASA NTRS 2 ·
NRC report (Oconee) 1 · FAA SDR 1 · BEA 1 · NASA NEPP 1 · NASA GRC (AIAA) 1 ·
DOE / Sandia (OSTI) 1 · Bell Labs (industry) 1.

## Failure modes seen (DERIVED)

Zener diodes (NRC LERs)
- failed zener -> channel / monitor inoperative (81-047, 83-024, 83-012, 82-040)
- zener short -> relay / inverter failure -> bus loss or trip (84-010, 78-012, 80-014)
- zener diodes passing spurious signals under over-voltage (Oconee 1992)

Signal / suppression diodes (NTSB, FAA SDR, BEA)
- shorted suppression diode -> PCDU failure (NYC03FA067)
- defective diode -> intermittent loss of actuator motor power (CHI96IA109)
- shorted GCU blocking diode -> total electrical loss (MIA99IA046); diode CR17 -> overvoltage (MIA98IA100)
- shorted diode inside a transformer -> overheat, smoke (MIA92LA167)
- open circuit from a failed solder joint (WPR16LA127)
- mechanical diode failure -> unprotected short (FAA SDR 2010FA0001125)
- diode cooler insulation failure -> short -> fire (BEA HB-PNP 2020)

LED / laser diodes
- burnt Schottky diodes in LED driver modules -> lighting loss (NHTSA 25V-519)
- contaminated LED chip -> lighting loss (NHTSA 26V-606)
- indium gasket short in a laser diode pump array (NASA LLIS 0989)
- ISS BCDU power rectifier quad diode module short from silver dendrites (NASA NEPP 2021)
- NEXT-C PPU rectifier diode thermal runaway (NASA GRC, 2018)
- laser diode bar array indium creep -> short / wire bond failure (NASA NTRS 20060013395)

Photodiodes
- broken wedge bond -> open circuit (Sandia, 1989)
- APD detector assembly electrical failure (NASA LLIS 1840)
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

1. Zener diode short under transient over-voltage (basis: NRC LER 78-012, Oconee 1992).
2. Suppression diode short -> upstream card damage (basis: NYC03FA067).
3. Diode open from a solder-joint fatigue failure (basis: WPR16LA127).
4. LED driver Schottky diode burnout from a supplier quality defect (basis: NHTSA 25V-519).
5. Laser diode facet damage / thermal runaway under high temperature (basis: NASA GRC NEXT-C).
6. Photodiode dark-current increase from package contamination (basis: Bell Labs 2001, NASA VIIRS).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
