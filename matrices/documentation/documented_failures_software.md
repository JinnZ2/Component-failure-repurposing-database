# Documented software failures — family 12

Status: twelfth family, same method as the earlier files. Written 2026-12-25 (UTC). 26 rows.

Files: `documented_failures_software.csv` (26 rows) and this note.
Suggested placement: `matrices/documented_failures_software.csv` and
`matrices/documentation/documented_failures_software.md`.

Family: software — the cases where the part was doing what it was told. Same
columns and evidence labels. No `components/` spec exists for software; this is
a new family, not one of the eleven hardware families.

## Counts (DERIVED from the 26 CSV rows)

By evidence: CAUSE 20 · FAILURE FOUND 4 · CONTEXT 2.

By source: NHTSA 6 · NTSB 5 · NRC 4 (LER) · CSB 3 · TSB Canada 1 · ATSB 1 ·
KNKT 1 · NRC NUREG/CR study 1 · NRC/INL study 1 · NASA 3 (MCO board, LLIS,
Leveson paper) · MIT/NASA paper 1.

## Failure modes seen (DERIVED)

Software / programming errors
- timing error from a script left running (NTSB DCA20CA003)
- software error in an autonomous flight control system (NTSB DCA25LA174)
- test software incorrect altitude reading (NTSB WPR25LA064)
- coding error -> incorrect speed code (NTSB DCA16FR006)
- dual FMC reset from a known software issue (NTSB DCA22LA133)
- incomplete software design requirement (TSB Canada A21F0092)
- ADIRU software anomaly not caught in certification (ATSB AO-2008-070)
- MCAS software using a single AOA input (KNKT 18.10.33.04)
- improper software programming -> CPU reset (NHTSA 25V-785)
- software error in FI-ECU (NHTSA 25V-031)
- ECU software condition -> stall (NHTSA 21V-615)
- BECM microprocessor OS fault (NHTSA 21V-109)
- ECU noise -> incorrect command processing (NHTSA 24E-086)
- hybrid ECU reset (NHTSA 14V-053)
- digital feedwater control programming error (NRC LER 96-004-00, 96-005-00)
- ICS controller software error (NRC LER 10-002-01, 10-002-02)
- unit conversion error in ground software (NASA Mars Climate Orbiter)
- flight software development process defects (NASA LLIS 2218)
- control system programming logic -> hydraulic shock (CSB Millard)
- control system data changes without alarms (CSB ITC)
- control system alert of EO injection failure (CSB Sterigenics)

Studies / statistics
- NRC: requirements errors + incomplete software > 53% of software errors in LERs
- NRC/INL: 43 DI&C-related LERs 2016-2023, 20 software-related

## Overlap with the hardware families (DERIVED)

These rows were already filed under a hardware family in earlier files because
the part named in the report was the hardware carrier; they are software cases:

| hardware file | case | software file | what it really is |
|---|---|---|---|
| integrated_circuits | IC-016 (NHTSA 25V-785) | SW-009 | ICM CPU reset from improper software programming |
| integrated_circuits | IC-020 (NHTSA 25V-031) | SW-010 | FI-ECU software error |
| integrated_circuits | IC-021 (NHTSA 21V-615) | SW-011 | VW ECU software |
| integrated_circuits | IC-017 (NHTSA 21V-109) | SW-012 | BECM microprocessor OS fault |
| integrated_circuits | IC-019 (NHTSA 24E-086) | SW-013 | Bendix ECU command processing |
| storage | STO-023 (NHTSA 21V-035) | not in software file | eMMC wear-out (hardware wear, not a software defect) |
| storage | STO-026 (NHTSA TSB MC-11019107) | not in software file | SSD improperly formatted (configuration, not code) |

The five integrated-circuits rows are duplicated in the software file
(SW-009..013) so the software file is self-contained. Keep one canonical home
if you dedupe.

## Gaps

- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No software case from the NRC's own LER database pulled individually this
  pass beyond the four above; the two NRC studies summarise more.
- No medical-device or industrial-PLC software case beyond the CSB rows.
- No row found where *repurposed* software caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Flash wear-out from software writing too often (basis: NHTSA 21V-035).
2. Configuration change by an unauthorised user (basis: CSB Millard).
3. Setpoint drift / miscalculation in a controller (basis: NRC study).
4. Software reuse without re-validation (basis: NRC study, NASA LLIS 2218).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
