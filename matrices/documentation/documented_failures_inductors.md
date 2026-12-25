# Documented inductor failures — family 6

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

## Counts (DERIVED from the 16 CSV rows)

By evidence: CAUSE 13 · FAILURE FOUND 2 · CONTEXT 1.

By subtype group: coil 9 · transformer 3 · inductor 2 · filter inductor 1 ·
choke / ballast 1.

By source: NTSB 6 · NHTSA 3 · NRC LER 2 · NASA NEPP 1 · NASA (Marshall/NAFP) 1 ·
NASA NTRS 1 · LANL investigation report 1 · DRDC scientific letter 1.

## Failure modes seen (DERIVED)

Coils (ignition, magnet)
- internal ground / arcing in an ignition coil -> loss of ignition (NTSB SEA01LA154)
- shorted 3-ohm coils without ballast resistors (NTSB ATL97LA053)
- cracked electronic ignition coil (NTSB CHI02LA274)
- foreign-object damage to charging coils (NTSB WPR20LA116)
- loose coil mount and detached lead (NTSB CEN23LA152)
- magnet coil energised without cooling water -> overheating, fire (LANL 2014)
- ignition coil kept energised -> overheating -> short (NHTSA 21V-264, 19V-743)
- plug-top ignition coil wires melt (NHTSA 15V-559)

Transformers (small)
- shorted primary windings of an inverter output transformer (NRC LER 81-022)
- overloaded transformer windings burned and faulted (NRC LER 03-002-00)
- soldered inductor lead break (NASA IMAGE MTR28xxd, L2-C)
- cracked / open inductors from bonding and thermal shock (NASA 19750002054)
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

1. Winding open from thermal cycling / mechanical stress (basis: NASA 19750002054, DRDC 2014).
2. Inter-turn short in a transformer winding from insulation ageing (basis: NRC LER 81-022, 03-002-00).
3. Core saturation from DC bias (from the repo's inductor spec; no incident found).
4. Solder-joint failure at an inductor lead under thermal vacuum (basis: NASA IMAGE).
5. Ignition coil overheating when left energised (basis: NHTSA 21V-264).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
