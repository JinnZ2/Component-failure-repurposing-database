# Documented inductor failures — family 6

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: sixth family, same method as the earlier files. Written 2026-12-25 (UTC). 16 rows.

Files: `documented_failures_inductors.csv` (16 rows) and this note.
Suggested placement: `matrices/documented_failures_inductors.csv` and
`matrices/documentation/documented_failures_inductors.md`.

Family: the four inductor specs in `components/inductors/` (air core, choke,
ferrite core, transformer). Same columns and evidence labels.

## Overlap note

The power-transformer rows (PWR-001 to PWR-023) in
`documented_failures_power_components.csv` are also transformers. This file holds
the smaller inductor-family rows: ignition coils, instrument / rod-drive
transformers, a filter inductor, a ballast choke, a magnet coil, and the NASA
inductor/transformer failure studies.

## Counts (computed from the 16 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 6 · FAILED HERE 4 · POSSIBLE CAUSE 3 · CONTEXT 1 · FAILURE FOUND 1 · STUDY 1.

By conditions: named 10 · NOT READ 3 · VOID 2 · NOT TIED 1.

By source: NTSB 6 · NHTSA 3 · NRC LER 2 · DRDC scientific letter 1 · LANL investigation report (DOE) 1 · NASA (Marshall / NAFP) 1 · NASA NEPP 1 · NASA NTRS 1.

By group: coil 9 · inductor 2 · transformer 2 · choke / ballast 1 · filter inductor 1 · survey, inductors and transformers 1.

By check: CONFIRMED 7 · CORRECTED 6 · NOT REACHED 2 · PARTLY 1.

## Failure modes seen (DERIVED)

Coils (ignition, magnet)
- internal ground / arcing in an ignition coil -> loss of ignition (NTSB SEA01LA154)
- shorted 3-ohm coils without ballast resistors (NTSB ATL97LA053)
- cracked electronic ignition coil (NTSB CHI02LA274)
- foreign-object damage to charging coils (NTSB WPR20LA116)
- loose coil mount and detached lead (NTSB CEN23LA152)
- magnet coil energised without cooling water -> overheating, fire (LANL 2014)
- ignition coil kept energised by engine control software after the engine was off -> overheating -> short
  (NHTSA 19V-743, then 21V-264 on the same vehicles: one history)
- plug-top ignition coil wires melt (NHTSA 15V-559)

Transformers and inductors (small)
- shorted primary windings of an inverter output transformer (NRC LER 81-022)
- surge suppressor failed -> transformer overloaded -> windings burned and faulted (NRC LER 03-002-00)
- soldered inductor lead break (NASA IMAGE MTR28xxd, L2-C)
- cracked / open inductors from thermal shock (NASA TM X-64853)
- magnetic components fail open more than short; insulation breakdown and solder joints (NASA survey)

Choke / filter
- 100 A inductive noise filter source of in-flight fire (NTSB LAX96FA284)
- ballast choke: open primary, shorted secondary, failed thermal switch (DRDC 2014)

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No ferrite-core specific failure case found (saturation / core damage).
- No air-core inductor case found in a public investigation database.
- No row found where a *repurposed* inductor caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Winding open from thermal cycling / mechanical stress (basis: NASA TM X-64853, which gives thermal shock; DRDC 2014 removed, not read).
2. Inter-turn short in a transformer winding from insulation ageing (basis: NRC LER 81-022 for the short only, no cause given there; 03-002-00 removed, it was an overload).
3. Core saturation from DC bias (from the repo's inductor spec; no incident found).
4. Solder-joint failure at an inductor lead under thermal vacuum (basis: NASA IMAGE).
5. Ignition coil overheating when left energised (basis: NHTSA 21V-264).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: IND-010, IND-016.
- Read only in part, or only as a copy or abstract: IND-015.
