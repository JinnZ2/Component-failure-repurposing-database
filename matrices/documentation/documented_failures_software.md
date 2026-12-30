# Documented software failures — family 12

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: twelfth family, same method as the earlier files. Written 2026-12-25 (UTC). 26 rows.

Files: `documented_failures_software.csv` (26 rows) and this note.
Suggested placement: `matrices/documented_failures_software.csv` and
`matrices/documentation/documented_failures_software.md`.

Family: software — the cases where the part was doing what it was told. Same
columns and evidence labels. No `components/` spec exists for software; this is
a new family, not one of the eleven hardware families.

## Counts (computed from the 28 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 12 · FAILED HERE 7 · STUDY 4 · CONTEXT 2 · POSSIBLE CAUSE 2 · FAILURE FOUND 1.

By conditions: named 19 · VOID 5 · NOT READ 3 · NOT TIED 1.

By source: NHTSA 6 · NTSB 5 · NRC LER 4 · CSB 3 · NASA LLIS 2 · KNKT 1 · MIT / NASA (paper) 1 · NASA (MCO Mission Failure Investigation Board) 1 · NASA NTRS (on the ATSB investigation) 1 · NHTSA TSB 1 · NRC / INL (PSAM 18) 1 · NRC paper 1 · TSB Canada 1.

By group: flight and flight test 7 · plant and process control 7 · vehicle 7 · survey or general lesson 4 · spacecraft 2 · rail 1.

By check: CORRECTED 12 · CONFIRMED 10 · NOT REACHED 3 · PARTLY 2 · COPY ONLY 1.

## Failure modes seen (DERIVED)

Software / programming errors
- timing error from a script left running (NTSB DCA20CA003)
- software error in an autonomous flight control system (NTSB DCA25LA174)
- test software incorrect altitude reading (NTSB WPR25LA064)
- coding error -> incorrect speed code (NTSB DCA16FR006)
- dual FMC reset from a known software issue: a distraction, not the cause (NTSB DCA22LA133)
- incomplete software design requirement (TSB Canada A21F0092)
- readings from an accelerometer known to be faulty let back in; not caught in certification (777, 2005;
  the row as received named a different flight)
- MCAS software using a single AOA input (KNKT 18.10.33.04)
- improper software programming -> CPU reset (NHTSA 25V-785)
- software error in FI-ECU (NHTSA 25V-031)
- ECU software condition -> stall (NHTSA 21V-615)
- BECM microprocessor OS fault (NHTSA 21V-109)
- ECU noise -> incorrect command processing (NHTSA 24E-086)
- control software damaging inverter transistors, then sometimes an ECU reset (NHTSA 14V-053)
- digital feedwater control programming error (NRC LER 96-004-00, 96-005-00)
- plant simulator that did not match the plant, so control settings were wrong (NRC LER 10-002, two revisions)
- unit conversion error in ground software (NASA Mars Climate Orbiter)
- flight software development process defects (NASA LLIS 2218)
- control system programming logic -> hydraulic shock (CSB Millard)

The software did what it was set to do
- alarm limits set far outside the working range (CSB ITC)
- alert given and cycle stopped, then a safeguard overridden by password (CSB Sterigenics)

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
| storage | STO-026 (NHTSA TSB MC-11019107) | SW-028 | SSD improperly formatted (configuration, not code) |
| storage | STO-019 (NASA LLIS 1483) | SW-027 | wrong settings let files fill the memory |
| transistors | TRN-010 (NHTSA 14V-053) | SW-014 | same recall: the software overheats the transistors |

IC-016, 017, 020, 021, STO-019 and STO-026 were moved here: this table is their one home. SW-013 and SW-014
are the same reports as IC-019 and TRN-010, which stay in the hardware tables. Count each once.

## Gaps

- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No software case from the NRC's own LER database pulled individually this
  pass beyond the four above; the two NRC studies summarise more.
- No medical-device or industrial-PLC software case beyond the CSB rows.
- No row found where *repurposed* software caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Flash wear-out from software writing too often (NHTSA 21V-035 ties the wear to writing; it does not name the program that wrote).
2. Withdrawn: in CSB Millard it was an operator clearing alarms after a power outage, not an unauthorised change.
3. Setpoint drift / miscalculation in a controller (basis: NRC study).
4. Software reuse without re-validation (basis: NRC study, NASA LLIS 2218).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: SW-003, SW-006, SW-023.
- Read only in part, or only as a copy or abstract: SW-005, SW-008, SW-015.
