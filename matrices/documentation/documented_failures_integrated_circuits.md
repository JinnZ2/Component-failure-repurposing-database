# Documented integrated-circuit failures — family 10

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: tenth family, same method as the earlier files. Written 2026-12-25 (UTC). 21 rows.

Files: `documented_failures_integrated_circuits.csv` (21 rows) and this note.
Suggested placement: `matrices/documented_failures_integrated_circuits.csv` and
`matrices/documentation/documented_failures_integrated_circuits.md`.

Family: the five IC specs in `components/integrated_circuits/` (communication
ICs, memory controllers, microcontrollers, power management, processors).
Same columns and evidence labels.

## Counts (computed from the 17 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 8 · STUDY 5 · CAUSE 2 · POSSIBLE CAUSE 2.

By conditions: named 8 · VOID 5 · NOT READ 3 · NOT TIED 1.

By source: NRC LER 7 · NASA / IEEE (NSREC) 2 · NASA NTRS 2 · NHTSA 2 · NASA LLIS 1 · NASA NEPP 1 · NTSB 1 · NTSB docket 1.

By group: circuit card / IC 8 · microprocessor / processor 5 · ECU / control module 2 · memory 2.

By check: CONFIRMED 8 · CORRECTED 6 · NOT REACHED 2 · PARTLY 1.

## Failure modes seen (DERIVED)

Circuit card / IC
- output driver card failure -> false signal -> valve closed -> reactor trip (NRC LER 00-005-00)
- operational amplifier failure on a process card -> reactor trip (NRC LER 89-024-00)
- universal card A204 failure -> spurious hi-hi level (NRC LER 98-004-00)
- transistor on a rod control regulation card failed -> rod insertion -> trip (NRC LER 04-003-00)
- feedwater valve control card output-stage infant mortality (NRC LER 02-003-00)
- intermittent IC failure -> BSCU outputs frozen -> nose gear 90 deg (NTSB CHI08IA022)
- CMOS latch-up from radiation (NASA LLIS 824; proton latchup 1997)
- ECM semiconductor missing insulation layer (NHTSA 22V-368)

Microprocessor / processor
- microprocessor module failure -> unplanned ESF actuation (NRC LER 95-001)
- VFD microprocessors non-responsive -> loss of recirculation pumps -> manual scram (NRC LER 06-002-00)
- Intel 80386/80486 single event upset and latchup (NASA NEPP)
- Intel 14 nm Broadwell heavy-ion failures on the PCH die (NASA NTRS 20160009771)
- DSP2100 catastrophic latchup (NASA NTRS 20060030827)
- processor in a reset loop (NTSB docket, locomotive event recorder)

ECU / module
- Bendix EC80 ECU: electrical noise and a weak signal -> incorrect processing (NHTSA 24E-086)

Memory
- CMOS SRAM proton-induced latchup -> ERS-1 instrument failure (NASA/IEEE 1992)
- flash memory IC bad (NTSB docket)

## Moved out

IC-016, IC-017, IC-020 and IC-021 are in `matrices/documented_failures_moved_out.csv`. They are
software faults with no damaged part named, and now sit in the software table as SW-009, 012, 010 and 011.

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No power-management IC specific case (shorted regulator, open control loop) found.
- No communication IC (transmitter burnout, protocol failure) specific case found.
- No row found where a *repurposed* IC caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Withdrawn as an inference, there is a named case: NHTSA 21V-035
   (STO-023 in `matrices/documented_failures_storage.csv`).
2. Power-management regulator short circuit (from the repo's spec; no incident found).
3. Cache errors / partial core failure (from the repo's processor spec; no incident found).
4. Address line failure in a memory controller (from the repo's spec; no incident found).
5. Communication IC transmitter burnout (from the repo's spec; no incident found).
6. Single-event upset causing a control-unit "crash" (basis: NASA Intel 80386/80486 testing. Lead only: after an A320 pitched down in 2025, FAA AD 2025-24-51
   names a flight control computer as a possible contributing factor and does not mention radiation).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: IC-002, IC-014.
- Read only in part, or only as a copy or abstract: IC-015.
