# Documented transistor failures — family 5

Status: fifth family, same method as the earlier files. Written 2026-12-25 (UTC). 23 rows.

Files: `documented_failures_transistors.csv` (23 rows) and this note.
Suggested placement: `matrices/documented_failures_transistors.csv` and
`matrices/documentation/documented_failures_transistors.md`.

Family: the five transistor specs in `components/transistors/` (BJT, MOSFET,
power, RF, switching). Same columns and evidence labels.

## Counts (DERIVED from the 23 CSV rows)

By evidence: CAUSE 15 · FAILURE FOUND 8.

By subtype group: MOSFET 7 · IGBT 7 · transistor (unspecified) 7 · BJT 1 ·
SCR / thyristor 1.

By source: NHTSA 5 · NRC LER 4 · NTSB 3 · NTSB safety recommendation 1 ·
NASA LLIS 1 · NASA lesson learned 1 · NASA NESC 1 · NASA NEPP 1 · NASA NTRS 1 ·
NASA/IEEE 1 · manufacturer report 1 · Fraunhofer 1 · wind-farm investigation 1 ·
BSEE 1.

## Failure modes seen (DERIVED)

MOSFET / power MOSFET
- short circuit gate-source-drain -> converter inoperable (NTSB CEN12FA091)
- thermal instability at low gate voltage -> thermal runaway (NASA NESC TB 10-01)
- radiation threshold-voltage shift -> stays on at zero gate (NASA Europa Clipper)
- single-event gate rupture (NASA/IEEE 1996)
- gate drive circuit JFET open -> MOSFETs slow to turn off (NASA NEPP)
- MOSFET short -> battery fire (King Song EUC, manufacturer report)

IGBT
- high-load damage in inverter IPM (NHTSA 11V-342)
- IGBT damage -> hybrid shutdown (NHTSA 14V-053)
- parallel-circuit imbalance -> solder degradation (NHTSA 13V-396)
- solder voids -> heat dissipation loss (NHTSA 15V-449)
- software-induced thermal stress (NHTSA 18V-684)
- wind-turbine converter thermal cycling (Fraunhofer)
- internal overcurrent -> IGBT explosion -> nacelle fire (China wind farm, 2020)

BJT / unspecified transistor
- open transistor Q24 in anti-skid unit (NTSB ATL95IA043)
- failed transistor in lead-lag amplifier -> spurious trip (NRC LER 88-001-01)
- aging regulating transistors -> power supply failure -> trip (NRC LER 89-006-00)
- defective transistors on card CI-242 (NRC LER 80-049)
- failed transistor on feedwater controller card -> trip (NRC LER 85-067-00)
- JANS 2N2222 BJT corrosion from laser-etched hole (NASA LLIS 30702)
- BJT gain loss from neutron irradiation (NASA NTRS 19900015962)

SCR (thyristor)
- SCR failure -> arc flash fire (BSEE Perdido, 2024)

## Gaps

- **CSB**: no row.
- **OSHA**: no accident-search row for a transistor.
- No FAA SDR row for this family.
- No RF transistor incident found in any database.
- No NTSB aviation case where a transistor was the probable cause; the two
  NTSB rows are component-failure findings.
- No row found where a *repurposed* transistor caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. MOSFET gate-oxide breakdown from overvoltage (basis: NASA SEGR, NESC TB 10-01).
2. IGBT bond-wire lift-off under thermal cycling (basis: Fraunhofer 2012).
3. BJT gain degradation from aging / radiation (basis: NASA NTRS 19900015962, NRC LER 89-006-00).
4. Transistor leakage causing bias shift in an amplifier (basis: NRC LER 88-001-01).
5. IGBT solder voiding from software-driven thermal stress (basis: NHTSA 15V-449, 18V-684).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.
