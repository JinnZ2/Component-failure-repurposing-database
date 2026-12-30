# Documented power-component failures — family 2

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: second family, same method as `documented_failures_capacitors.md`.
Written 2026-12-25 (UTC). 57 rows.

Files: `documented_failures_power_components.csv` (57 rows) and this note.
Suggested placement: `matrices/documented_failures_power_components.csv` and
`matrices/documentation/documented_failures_power_components.md`.

Family: the three power-component specs in `components/power_components/`
(power diodes, power transformers, voltage regulators). Same columns and
evidence labels as the capacitor file.

## Counts (computed from the 57 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 31 · HAZARD 9 · CAUSE 8 · CONTEXT 3 · FAILURE FOUND 3 · POSSIBLE CAUSE 2 · CLEARED 1.

By conditions: VOID 24 · named 16 · NOT TIED 10 · NOT READ 7.

By source: NRC LER 18 · NTSB 12 · OSHA 10 · NHTSA 5 · BSEE 4 · NRC PNO 3 · NRC Event Notification 2 · CSB 1 · NHTSA TSB 1 · NRC Special Report 1.

By group: transformer 23 · voltage regulator 19 · power diode / rectifier 15.

By check: CONFIRMED 27 · CORRECTED 24 · NOT REACHED 6.

## Failure modes seen (DERIVED)

Transformers
- first reported as an explosion, corrected the same day: transformer intact, fault in the 12 kV buswork (PWR-005, 2000-05-15)
- internal winding fault -> tank rupture -> oil/gas fire (NRC LER 15-004-00, 05-002-00; 2021-001-00; PNO-I-10-006; PNO-II-81-48; 2004-06-18; Brunswick 2000)
- moisture -> insulation failure -> short circuit on re-energising (BSEE 2009 Transocean)
- secondary make-up box arc at diode-bank connection -> oil fire (BSEE 2011)
- primary-to-secondary winding fault -> arc flash (BSEE 2007)
- overheating -> fire (BSEE 2004)
- hazard: arc flash / electrocution while working on or testing transformers (10 OSHA rows)

Power diodes / rectifiers
- shorted diode -> transformer overheat -> smoke (NTSB MIA92LA167)
- open circuit from a failed solder joint (NTSB WPR16LA127)
- shorted diode / SCR -> inverter failure -> reactor trip (NRC LER 91-005-00, 83-059/03L, 85-052-00, 81-021/03L, 96-004-00)
- shorted relay suppression diode -> spurious ESF actuation (NRC LER 07-007-00)
- failed power diode on EDG rectifier (NRC LER 04-006-00)
- diode thermal fatigue in alternator rectifiers -> no output / short -> stall, fire (NHTSA 14V-634, 17V-435, 16V-739, 17V-741)

Voltage regulators
- failed regulator -> overvoltage -> electrical fire (NTSB DEN92IA046)
- failed regulator -> total electrical failure -> forced landing (NTSB CEN15LA369, ANC01LA145, FTW98LA118, FTW99LA059, ATL02LA024)
- water intrusion into an engine-compartment-mounted regulator -> in-flight fire (NTSB NYC08FA292)
- loose regulator output connection -> loss of ignition power (NTSB CEN16LA167)
- NRC: EDG range potentiometer R3, manual regulator arc, defective firing card, mode transfer relay, RPS MG regulator instability, main generator voltage control, exciter-regulator / isolation transformer T54, AVR failure (8 LER/Special Report rows)
- NHTSA: low-resistance short in generator voltage regulator -> fire (10V-138); sporadic overvoltage (TSB)

## Gaps

- **CSB**: one row only, and it is CONTEXT (Arkema 2017: flood water reached the
  main transformers and cut power). No CSB investigation was found where a
  transformer, diode or regulator is the cause.
- **No FAA SDR query** (same gap as the capacitor file).
- **No maritime (MAIB/ATSB/TSB) rows** this time: the searches returned none that
  named these components.
- 10 of the 57 rows are OSHA HAZARD rows (arc flash / electrocution), not
  component failures; they are labelled HAZARD.
- Type detail (winding material, diode chemistry, regulator model) is only what
  the report states; many are "type not stated" in effect.
- No row found where a *repurposed* power component caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Transformer winding insulation ageing -> inter-turn fault (basis: NRC LER 15-004-00, 05-002-00).
2. Transformer moisture ingress during de-energised periods -> flashover on energising (basis: BSEE 2009).
3. Alternator diode thermal fatigue under cyclic load (basis: NHTSA 14V-634, 17V-435).
4. Diode solder-joint fatigue -> open circuit (basis: NTSB WPR16LA127).
5. Voltage regulator overvoltage -> load damage (basis: NTSB DEN92IA046).
6. Voltage regulator loose output connection -> loss of excitation/ignition (basis: NTSB CEN16LA167).
7. EDG voltage regulator potentiometer drift -> loss of voltage control (basis: NRC LER 02-002-00).

## How to extend to the next family

Same four steps as the capacitor note: list subtypes from `components/<family>/`,
query the databases, one row per incident with an evidence label and a quoted
phrase, recount with a script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: PWR-015, PWR-016, PWR-018, PWR-019, PWR-022, PWR-023.
- Read only in part, or only as a copy or abstract: none.
