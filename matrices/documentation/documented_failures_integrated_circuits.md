# Documented integrated-circuit failures — family 10

Status: tenth family, same method as the earlier files. Written 2026-12-25 (UTC). 21 rows.

Files: `documented_failures_integrated_circuits.csv` (21 rows) and this note.
Suggested placement: `matrices/documented_failures_integrated_circuits.csv` and
`matrices/documentation/documented_failures_integrated_circuits.md`.

Family: the five IC specs in `components/integrated_circuits/` (communication
ICs, memory controllers, microcontrollers, power management, processors).
Same columns and evidence labels.

## Counts (DERIVED from the 21 CSV rows)

By evidence: CAUSE 15 · FAILURE FOUND 6.

By subtype group (hand-grouped): circuit card / IC 9 · microprocessor / processor 8 ·
ECU / module software 3 · memory 1.

By source: NRC LER 7 · NHTSA 6 · NASA NTRS 2 · NASA/IEEE 2 · NTSB 1 · NTSB docket 1 ·
NASA NEPP 1 · NASA LLIS 1.

## Failure modes seen (DERIVED)

Circuit card / IC
- output driver card failure -> false signal -> valve closed -> reactor trip (NRC LER 00-005-00)
- operational amplifier failure on a process card -> reactor trip (NRC LER 89-024-00)
- universal card A204 failure -> spurious hi-hi level (NRC LER 98-004-00)
- rod control regulation card failure -> rod insertion -> trip (NRC LER 04-003-00)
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
- ICM CPU reset -> loss of drive power (NHTSA 25V-785)
- BECM microprocessor reset -> HV contactors open (NHTSA 21V-109)
- processor in a reset loop (NTSB docket, locomotive event recorder)

ECU / module software
- Bendix EC80 ECU electrical noise -> incorrect processing (NHTSA 24E-086)
- FI-ECU software error -> engine stall (NHTSA 25V-031)
- VW ECU software -> stall at stop (NHTSA 21V-615)

Memory
- CMOS SRAM proton-induced latchup -> ERS-1 instrument failure (NASA/IEEE 1992)
- flash memory IC bad (NTSB docket)

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No power-management IC specific case (shorted regulator, open control loop) found.
- No communication IC (transmitter burnout, protocol failure) specific case found.
- No row found where a *repurposed* IC caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Flash wear-out after many erase cycles (from the repo's microcontroller spec; no incident found).
2. Power-management regulator short circuit (from the repo's spec; no incident found).
3. Cache errors / partial core failure (from the repo's processor spec; no incident found).
4. Address line failure in a memory controller (from the repo's spec; no incident found).
5. Communication IC transmitter burnout (from the repo's spec; no incident found).
6. Single-event upset causing a control-unit "crash" (basis: NASA Intel 80386/80486 testing).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
