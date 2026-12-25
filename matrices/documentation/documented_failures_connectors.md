# Documented connector failures — family 7

Status: seventh family, same method as the earlier files. Written 2026-12-25 (UTC). 32 rows.

Files: `documented_failures_connectors.csv` (32 rows) and this note.
Suggested placement: `matrices/documented_failures_connectors.csv` and
`matrices/documentation/documented_failures_connectors.md`.

Family: the three connector specs in `components/connectors/` (board-to-wire,
edge connectors, pin headers). Same columns and evidence labels.

## Counts (DERIVED from the 32 CSV rows)

By evidence: CAUSE 24 · FAILURE FOUND 8.

By subtype group: connector 24 · pin / header connector 5 · circular (cannon
plug) connector 3.

By source: NHTSA 7 · NTSB 6 · NASA LLIS 6 · NRC LER 3 · BSEE 3 · NASA NTRS 2 ·
NRC LER (Catawba 2) 1 · NRC Bulletin 1 · NRC/Sandia 1 · IEEE/NRC paper 1 ·
BSEE QC-FIT 1.

## Failure modes seen (DERIVED)

- short in connector -> fire (NTSB ATL92IA025, DCA01MA005, ATL99IA015)
- unseated / pushed-back pin -> intermittent connection -> system failure
  (NTSB CHI04FA031, MIA95IA194, ERA22LA322)
- contamination (lavatory fluid, water, salt) -> pin-to-pin short (NTSB DCA01MA005;
  NHTSA 22V-024, 22V-875, 16V-202, 22V-533, 24V-445, 25V-453)
- oxidation / corrosion / dirt -> high resistance, open circuit
  (NRC/Sandia SAND 96-0344: 48% of connector failure reports; cause 44%)
- bent / deformed pins (NASA LLIS 316, 470; NASA NTRS 20130011503)
- mis-mating (NASA LLIS 53, 386, 579)
- cryogenic loss of connection from moisture freezing (NASA LLIS 6144)
- vibration fatigue of connector pins (NASA NTRS 20080043565)
- insulation outgassing -> conductive deposit -> ground (NRC LER, Catawba 2)
- boot seal leak / missing sealing plugs -> moisture path (NRC Bulletin 77-05; NRC LER 78-007)
- loose cable gland / connector -> water ingress -> arc flash (BSEE 2009)
- ribbon cable / Molex connector disturbance -> voltage drop -> ESD (BSEE 2012)
- connector bolt stress-corrosion cracking (BSEE QC-FIT 2012)
- worn plug contacts (IEEE/NRC 1990)
- connector failure statistics: NPRDS 335 reports — high resistance/open 48%, bent 24%,
  short to ground 12%; oxidation/corrosion/dirt 44% (NRC/Sandia SAND 96-0344)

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
4. Pin retention loss (contact backing out) from thermal cycling (basis: NTSB CHI04FA031, MIA95IA194).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
