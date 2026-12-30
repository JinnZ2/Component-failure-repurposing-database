# Documented connector failures — family 7

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: seventh family, same method as the earlier files. Written 2026-12-25 (UTC). 32 rows.

Files: `documented_failures_connectors.csv` (32 rows) and this note.
Suggested placement: `matrices/documented_failures_connectors.csv` and
`matrices/documentation/documented_failures_connectors.md`.

Family: the three connector specs in `components/connectors/` (board-to-wire,
edge connectors, pin headers). Same columns and evidence labels.

## Counts (computed from the 31 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 10 · POSSIBLE CAUSE 7 · FAILED HERE 6 · STUDY 4 · FAILURE FOUND 2 · CONTEXT 1 · DEFECT ONLY 1.

By conditions: named 21 · NOT TIED 4 · NOT READ 3 · VOID 2 · VOID behind a state 1.

By source: NHTSA 7 · NASA LLIS 6 · NTSB 6 · BSEE 3 · NRC LER 3 · NASA NTRS 2 · IEEE / NRC (paper) 1 · NRC / SANDIA 1 · NRC Bulletin 1 · NRC LER (Catawba 2) 1.

By group: connector 19 · survey or general lesson 5 · pin / header connector 4 · circular (cannon plug) connector 3.

By check: CONFIRMED 14 · CORRECTED 14 · NOT REACHED 2 · PARTLY 1.

## Failure modes seen (DERIVED)

- short in connector -> fire (NTSB ATL92IA025, DCA01MA005, ATL99IA015)
- unseated / pushed-back pin -> intermittent connection -> system failure
  (NTSB CHI04FA031, MIA95IA194, ERA22LA322)
- contamination (lavatory fluid, water, salt) -> pin-to-pin short (NTSB DCA01MA005;
  NHTSA 22V-024, 22V-875, 16V-202, 22V-533, 24V-445, 25V-453)
- oxidation / corrosion / dirt -> high resistance, open circuit
  (NRC/Sandia SAND 96-0344: 48% of connector failure reports; cause 44%)
- bent / deformed pins (NASA LLIS 316, 470; NASA NTRS 20130011503)
- mis-mating (NASA LLIS 53 and 386, which are the same event, the Magellan battery fire; 579)
- cryogenic loss of connection from moisture freezing (NASA LLIS 6144; traced after STS-122)
- vibration fatigue of connector pins (NASA NTRS 20080043565)
- insulation outgassing -> conductive deposit -> ground (NRC LER, Catawba 2)
- boot seal leak / missing sealing plugs -> moisture path (NRC Bulletin 77-05; NRC LER 78-007)
- loose cable gland / connector -> water ingress -> arc flash (BSEE 2009)
- ribbon cable / Molex connector disturbance -> voltage drop -> EDS, emergency disconnect sequence (BSEE 2012)
- worn plug contacts (IEEE/NRC 1990)
- connector failure statistics: NPRDS 335 reports — high resistance/open 48%, bent 24%,
  short to ground 12%; oxidation/corrosion/dirt 44% (NRC/Sandia SAND 96-0344)

## Moved out

CON-032, the H4 connector bolts, is in `matrices/documented_failures_moved_out.csv`. It is a
mechanical coupling, not an electrical connector.

## Gaps

- **CSB**: no row.
- **OSHA**: no row.
- **FAA SDR**: not queried for this family.
- No edge-connector-specific failure case found (all rows are wire-to-board /
  circular / header types).
- No row found where a *repurposed* connector caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Fretting corrosion at a mated pin interface under vibration (from the repo's
   connector spec; no incident found).
2. Housing fatigue / latch failure (from the repo's spec; no incident found).
3. Solder-joint failure at a pin header (from the repo's spec; no incident found).
4. Pin retention loss (contact backing out) from thermal cycling (basis withdrawn: thermal cycling is not in CHI04FA031, nor in the summary of MIA95IA194, which could not be read).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: CON-003, CON-013.
- Read only in part, or only as a copy or abstract: CON-012.
