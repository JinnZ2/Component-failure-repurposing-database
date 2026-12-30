# Documented sensor failures — family 8

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: eighth family, same method as the earlier files. Written 2026-12-25 (UTC). 37 rows.

Files: `documented_failures_sensors.csv` (37 rows) and this note.
Suggested placement: `matrices/documented_failures_sensors.csv` and
`matrices/documentation/documented_failures_sensors.md`.

Family: the five sensor specs in `components/sensors/` (chemical, magnetic,
optical, pressure, temperature). Same columns and evidence labels.

## Counts (computed from the 37 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 13 · CAUSE 9 · STUDY 5 · CONTEXT 3 · FAILURE FOUND 3 · POSSIBLE CAUSE 3 · DEFECT ONLY 1.

By conditions: named 19 · VOID 13 · NOT TIED 3 · VOID behind a state 2.

By source: NRC LER 11 · NTSB 8 · NHTSA 6 · NASA NTRS 3 · BSEE 2 · CSB 2 · NASA LLIS 2 · NASA NTRS (Apollo experience report) 1 · NHTSA ODI 1 · NTSB response 1.

By group: pressure / level / air data sensor 16 · position / accelerometer sensor 6 · temperature sensor 6 · chemical / gas sensor 4 · optical / smoke detector 4 · magnetic / position switch 1.

By check: CORRECTED 18 · CONFIRMED 16 · PARTLY 2 · COPY ONLY 1.

## Failure modes seen (DERIVED)

Pressure / level / air data
- pitot / air data icing or blockage -> unreliable airspeed (NTSB NYC05MA083, DCA09IA064, DCA03IA005;
  in AAR-75-13 the pitot heaters had not been switched on)
- erroneous AOA, cause disputed: vane struck off by a bird (NTSB) or heater power fault (Ethiopian report) (Ethiopian 302)
- sensor bellows / diaphragm / spring failure (NRC LER 82-026, 82-034, 93-004-01)
- conductive particulates in fill fluid -> level transmitter high (NRC LER 95-002-00)
- strain gauge non-linearity / drift (NRC LER 79-020, 81-019)
- water condensation in transmitter (NRC LER 81-035)
- loose resistor on terminal block (NRC LER 83-040)
- strain gauge shifts, non-ohmic strain gauges (NASA Apollo LM)
- viton left in after a leak check -> sensor reading froze during ascent (NASA STS-91)
- pressure transducer burst: its silicone fill oil reacted with the oxidiser (NASA LLIS 1380)

Temperature
- RTD connection embrittlement (NRC LER 86-005-00)
- RTD failed -> false high temperature -> manual trip (NRC LER 06-003-00)
- RTD thermal contact loss -> slow response (NRC LER 92-008-00)
- RTD failures from thermally-induced stress (NASA LLIS 1581)
- thermocouple anomalies: shorts, pickup, leaks (NASA NTRS 20210000712)
- Apollo thermocouple read zero; temperature drift (Apollo CSM report)

Optical / smoke
- smoke detection delayed >= 20 min (NTSB AAR-07/07)
- no smoke detectors in the fire area (NTSB MAR-20/03; MIR-25/24)
- engine-room smoke detector did not signal (NTSB MIR-22/19)

Chemical / gas
- H2S sensors not communicating with the alarm panel (CSB Aghorn)
- LEL detectors poisoned by silicone -> unresponsive (CSB AB Specialty)
- gas detectors non-operable / failed bump test (BSEE Safety Alert 328)
- detectors bypassed or too far away, no alarm (BSEE Atlantis 2018)

Position / accelerometer / Hall
- crankshaft position sensor overheating (NHTSA 07V-527)
- crank/cam sensor intermittent (NHTSA 16V-907)
- improper solder joint in sensor circuit board (NHTSA 03V-455)
- remote accelerometer sensor solder damage (NHTSA 20E-052)
- Hall effect buckle switch connector (NHTSA 24V-510)
- seat position switch contact (NHTSA 21V-230)
- front airbag crash sensor corrosion (NHTSA ODI RQ09-003)

## Gaps

- **OSHA**: no row.
- **FAA SDR**: not queried for this family.
- No optical-sensor (photodiode) incident here — photodiode rows are in the
  diodes file.
- No magnetic sensor case other than Hall position switches.
- No row found where a *repurposed* sensor caused an incident.

## PROPOSED — failure modes inferred (no single named case)

1. Sensor drift over life without a calibration reference (basis: NRC LER 81-019, 79-020).
2. Open circuit in a sensor lead (basis: Apollo CSM report, which says open connections; vibration is not in it).
3. Chemical sensor poisoning by a process contaminant (basis: CSB AB Specialty).
4. Sensor element fouling / contamination by moisture (basis: NRC LER 81-035).
5. Temperature sensor self-heating error (from the repo's sensor spec; no incident found).

## How to extend to the next family

Same four steps: list subtypes from `components/<family>/`, query the databases,
one row per incident with an evidence label and a quoted phrase, recount with a
script.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: none.
- Read only in part, or only as a copy or abstract: SEN-012, SEN-016, SEN-029.
