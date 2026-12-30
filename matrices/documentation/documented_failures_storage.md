# Documented storage failures — family 11 (last)

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: eleventh and last family, same method as the earlier files. Written 2026-12-25 (UTC). 27 rows.

Files: `documented_failures_storage.csv` (27 rows) and this note.
Suggested placement: `matrices/documented_failures_storage.csv` and
`matrices/documentation/documented_failures_storage.md`.

Family: the five storage specs in `components/storage/` (EEPROM, flash memory,
hard drives, optical media, SD cards). Same columns and evidence labels.

## Counts (computed from the 25 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 10 · CAUSE 5 · CONTEXT 5 · STUDY 4 · FAILURE FOUND 1.

By conditions: named 10 · NOT READ 9 · VOID 5 · NOT TIED 1.

By source: NRC LER 10 · NASA NEPP 3 · NTSB 3 · NASA NTRS 2 · NHTSA TSB 2 · NTSB docket 2 · NASA LLIS 1 · NHTSA 1 · NHTSA ODI 1.

By group: flash memory chip 7 · memory card 6 · data logger 5 · disk 4 · EEPROM 2 · computer memory 1.

By check: CORRECTED 13 · CONFIRMED 7 · NOT REACHED 4 · PARTLY 1.

## Failure modes seen (DERIVED)

Flash memory / eMMC
- eMMC wear-out at 3,000 P/E cycles -> filesystem lost (NHTSA 21V-035; ODI EA20-003)
- bit failures at 1,000 P/E cycles, in a laboratory test (NASA NEPP 2008)
- single chip errors during erase cycles (NASA LLIS 11201)
- SILC retention failures (NASA NTRS 20110023046)
- single event transients -> read errors (NASA NEPP Ladbury 2013)
- flash chips found cracked after a crash (NTSB CEN13FA456; by their own quotes also DCA07MA003, DCA21FA174
  and two dockets, which could not be opened)

EEPROM
- single bit failures / weak cells (NASA NTRS 20060040149; NASA NEPP EEPROM guideline)

Disk / data logger memory
- computer memory failure -> incore alarm inoperable (NRC LER 87-014-00)
- rapid access disk track failure (NRC LER 81-082)
- disk transmission error from high room temperature (NRC LER 81-061, 81-065)

Not a storage part, though the row sits here
- control circuit board told a healthy disk to stop (NRC LER 79-035)
- relays, a circuit board and a typer in data loggers (NRC LER 79-011, 81-016, 81-010)
- a data logger that stopped and ran again once reloaded, cause not found (NRC LER 79-058, 79-127)

SD card / SSD
- SD card already damaged -> camera retries without end -> heat -> card can melt (NHTSA TSB MC-10224125)
- SD card hairline fracture through silicon (NTSB docket)
- SD card too slow for the camera; no card failed (NHTSA TSB MC-11039287)

## Moved out

STO-019 and STO-026 are in `matrices/documented_failures_moved_out.csv`. Neither report names a
damaged part. They now sit in the software table as SW-027 and SW-028.

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **BSEE**: no row.
- **FAA SDR**: not queried for this family.
- No optical-media (CD/DVD) failure case found.
- No hard-drive mechanical failure (head crash) case found in a public
  investigation database.
- No row found where a *repurposed* storage device caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Hard-drive head crash (from the repo's storage spec; no incident found).
2. Optical media surface scratches / read errors (from the repo's spec; no incident found).
3. EEPROM write failure (from the repo's spec; no incident found).
4. Bad blocks / bad sectors accumulating with use (from the repo's spec; no incident found).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: STO-001, STO-003, STO-004, STO-005.
- Read only in part, or only as a copy or abstract: STO-016.
