# Documented storage failures — family 11 (last)

Status: eleventh and last family, same method as the earlier files. Written 2026-12-25 (UTC). 27 rows.

Files: `documented_failures_storage.csv` (27 rows) and this note.
Suggested placement: `matrices/documented_failures_storage.csv` and
`matrices/documentation/documented_failures_storage.md`.

Family: the five storage specs in `components/storage/` (EEPROM, flash memory,
hard drives, optical media, SD cards). Same columns and evidence labels.

## Counts (DERIVED from the 27 CSV rows)

By evidence: CAUSE 15 · FAILURE FOUND 7 · CONTEXT 5.

By subtype group: flash memory / eMMC 10 · memory / data logger 6 ·
disk / disk drive 4 · SD card 3 · EEPROM 2 · SSD 2.

By source: NRC LER 10 · NTSB 5 (3 report + 2 docket) · NASA 7 (NEPP 3, NTRS 2,
LLIS 2) · NHTSA 5 (TSB 3, recall 1, ODI 1).

## Failure modes seen (DERIVED)

Flash memory / eMMC
- eMMC wear-out at 3,000 P/E cycles -> filesystem lost (NHTSA 21V-035; ODI EA20-003)
- bit failures at 1,000 P/E cycles (NASA NEPP 2008)
- single chip errors during erase cycles (NASA LLIS 11201)
- flash memory overburden -> reset loop (NASA LLIS 1483)
- SILC retention failures (NASA NTRS 20110023046)
- single event transients -> read errors (NASA NEPP Ladbury 2013)
- cracked flash chips from impact (NTSB DCA07MA003, CEN13FA456, DCA21FA174, NTSB dockets)

EEPROM
- single bit failures / weak cells (NASA NTRS 20060040149; NASA NEPP EEPROM guideline)

Disk / data logger memory
- computer memory failure -> incore alarm inoperable (NRC LER 87-014-00)
- rapid access disk track failure (NRC LER 81-082)
- disk transmission error from high room temperature (NRC LER 81-061, 81-065)
- disk stop signal from a control board failure (NRC LER 79-035)
- multiplexer failure at computer I/O (NRC LER 79-011)
- data logger failures (NRC LER 79-058, 79-127, 81-016, 81-010)

SD card / SSD
- SD card damaged -> continuous read/write -> overheating/melting (NHTSA TSB MC-10224125)
- SD card hairline fracture through silicon (NTSB docket)
- SD card insufficient write/read speed (NHTSA TSB MC-11039287)
- SSD improperly formatted (NHTSA TSB MC-11019107)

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
