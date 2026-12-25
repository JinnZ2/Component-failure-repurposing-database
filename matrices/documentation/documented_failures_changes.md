# Changes made to the documented-failure tables

Every cell that differs from the files as received, and why. Checked and changed by Claude, 2026-12-24.
322 cells in 182 rows. Labels changed from CAUSE to FAILED HERE by the conditions rule are not listed cell by cell: `evidence_as_received` holds the old label in every row. The received files are the earlier commits marked "as received" on these paths.

How the reports were read. For 131 rows the whole agency file (NTSB, NHTSA, BSEE, CSB, NASA) was downloaded and the quote was found in it: 122 by script, 9 by eye where the file is a scan, a picture or split by a footnote. "Read in the agency file" means the analysis and findings were read there, not every page. The rest were read through a page reader that returns excerpts, not end to end; about 60 of those were opened a second time and asked only for what led to the failure.
Many of the older reports are poor scans. A quote marked as matching was seen in the reader's excerpt.

Rows moved to `matrices/documented_failures_moved_out.csv` are listed at the end.

## CAP-001

Why: Report says the capacitors were ceramic. Probable cause is the card design, so CAUSE becomes FAILURE FOUND. Subtype and summary corrected.

- `subtype`
  - was: Input filter capacitor (type not stated)
  - now: Ceramic (input filter capacitor, 4.7 uF 50 V)
- `failure_mode`
  - was: Short circuit
  - now: Short circuit (capacitors or reference diode; report does not say which first)
- `event_summary`
  - was: Cirrus SF50 on ground, Santa Monica: 4 parallel input filter capacitors in an audio interface card shorted; current-limiting resistor overheated, fire destroyed the cabin
  - now: Cirrus SF50 on ground, Santa Monica: an audio interface card shorted at its input filter capacitors or reference diode; the wire-wound current-limiting resistor overheated and the fire destroyed the cabin; same report as RES-012
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## CAP-003

Why: The docket link now lands on the docket home page; link replaced with the final report, which has the quote.

- `url`
  - was: https://data.ntsb.gov/Docket?ProjectID=73299
  - now: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateFinalReport/73299/pdf

## CAP-012

Why: The full bulletin names capacitor C306, the same part as CAP-013. Subtype and summary corrected.

- `subtype`
  - was: Static inverter capacitor (type not stated)
  - now: Capacitor C306 (type not stated)
- `event_summary`
  - was: Airbus A320-214, G-EZWX: cockpit additional electrical supply static inverter overheated; source traced to a capacitor; third such failure in the operator's fleet since Aug 2014
  - now: Airbus A320-214, G-EZWX: cockpit additional electrical supply static inverter overheated; source traced to capacitor C306, which had not been quality-screened before fitting; third such failure in the operator's fleet since Aug 2014

## CAP-015

Why: Report number was the number of a safety recommendation; the report is AAIU 2018-020. Quote made word for word.

- `report_id`
  - was: IRLD2018011
  - now: AAIU 2018-020
- `report_phrase`
  - was: the failure of the C602 (1-001-0306-0136) capacitor within the number two static inverter
  - now: a failure of the C602 (1-001-0306-0136) capacitor within the number two static inverter

## CAP-019

Why: The page describes a NiMH battery string and names no capacitor. FAILURE FOUND becomes CLEARED. The fuller Chinese report was not read.

- `subtype`
  - was: Supercapacitor energy storage unit (LCL filter)
  - now: No capacitor named (LCL filter, NiMH battery tram)
- `event_summary`
  - was: Kaohsiung LRT T05: supercapacitor energy storage (ACR) unit smoke and sparks; probable cause was LCL filter insulation deterioration, not the supercapacitor cells
  - now: Kaohsiung LRT T05: smoke and sparks from the fast-charge storage unit; probable cause was insulation deterioration in the LCL filter; the storage described is a NiMH battery string, and the page names no capacitor or supercapacitor
- `evidence`
  - was: FAILURE FOUND
  - now: CLEARED

## CAP-022

Why: One row holds two incidents; polypropylene is stated only for the first. Summary corrected. Incidents are undated in the alert.

- `event_summary`
  - was: BSEE Safety Alert 466: UPS inverter capacitors failed from excessive current (bulging, discoloration); heat evaporated the capacitor solution and raised pressure
  - now: BSEE Safety Alert 466, three unnamed incidents: in incident 1 polypropylene capacitors in the UPS inverter failed from excessive current (bulging, discoloration); in incident 3 heat evaporated the solution inside a capacitor (type not stated) and raised pressure

## CAP-024

Why: No capacitor failed: "to replace the 6 capacitors prior to their failure". FAILURE FOUND becomes DEFECT ONLY. The quoted wording and the number 2001-020 were not found in the letter.

- `evidence`
  - was: FAILURE FOUND
  - now: DEFECT ONLY

## CAP-025

Why: Report title and cause name the capacitor, so FAILURE FOUND becomes CAUSE. The part sat in the flow indicating controller. Report says electrolytic, not aluminum.

- `event_summary`
  - was: Quad Cities: Safe Shutdown Makeup Pump tripped in quarterly test; electrolytic capacitor in the flow switch failed
  - now: Quad Cities: Safe Shutdown Makeup Pump inoperable; electrolytic capacitor C23 in the flow indicating controller failed from age
- `evidence`
  - was: FAILURE FOUND
  - now: CAUSE

## CAP-026

Why: Same C-2 capacitor problem as CAP-027 to CAP-029, all at D.C. Cook. Plant and part number added.

- `subtype`
  - was: Capacitor C-2 (type not stated)
  - now: Capacitor C-2 (Sprague 330 P 72, type not stated)
- `event_summary`
  - was: Control room instrument distribution inverter IV failed; reactor trip and safety injection; commutating capacitor C-2 shorted
  - now: D.C. Cook 1: control room instrument distribution inverter IV failed; reactor trip and safety injection; commutating capacitor C-2 shorted; high ambient temperature named for the repeated C-2 failures

## CAP-027

Why: Report number is not legible in the scan; CAP-028 cites it as an earlier report. Plant and heat added.

- `event_summary`
  - was: 120 V AC vital bus inverter (CRID IV) failed; capacitor C-2 failed and blew a fuse; reactor trip
  - now: D.C. Cook 2: 120 V AC vital bus inverter (CRID IV) failed; capacitor C-2 failed and blew a fuse; operating temperature above the rated design temperature; reactor trip

## CAP-028

Why: Report number not legible in the scan. Plant and part number added. The report rules out heat this time and says no reason was found.

- `subtype`
  - was: Capacitor C2 (type not stated)
  - now: Capacitor C2 (Sprague 330 P 72, type not stated)
- `event_summary`
  - was: Loss of 120 V AC vital bus inverter; shorted C2 capacitor on the shorting circuit board; reactor trip
  - now: D.C. Cook 2: loss of 120 V AC vital bus inverter; shorted C2 capacitor on the shorting circuit board; reactor trip

## CAP-029

Why: Plant and heat added.

- `subtype`
  - was: Capacitor C-2 (Sprague 330 P72)
  - now: Capacitor C-2 (Sprague 330 P72, type not stated)
- `event_summary`
  - was: Reactor trip from loss of reactor coolant pump flow indication; C-2 capacitor failed and blew a fuse
  - now: D.C. Cook 2: reactor trip from loss of reactor coolant pump flow indication; C-2 capacitor failed and blew a fuse; operating above rated design temperature

## CAP-030

Why: The quote was not in the report; replaced with words that are. Two independent failures caused the trip, this is one.

- `failure_mode`
  - was: Failed -> reactor trip
  - now: Shorted (internal fabrication defect) -> reactor trip
- `event_summary`
  - was: Reactor trip due to I&C failures; failed electrolytic capacitor in the steam generator 34 low level bistable LC-447D
  - now: Indian Point 3: reactor trip from two independent instrumentation failures; one was a shorted electrolytic capacitor in the steam generator 34 low level bistable LC-447D
- `report_phrase`
  - was: Failed electrolytic capacitor from SG 34 low level bistable LC-447D
  - now: an electrolytic capacitor had shorted

## CAP-031

Why: Quote was reworded; replaced with the report wording.

- `report_phrase`
  - was: breakdown of input filtering capacitor dielectric
  - now: the breakdown of the dielectric of an input filtering capacitor

## CAP-032

Why: Quote matches. The filing lists no failures in the field, so CAUSE becomes DEFECT ONLY.

- `evidence`
  - was: CAUSE
  - now: DEFECT ONLY

## CAP-035

Why: Quote matches. This is the supplier filing behind the other three: one defect, four rows. The filing leaves the cause line blank and says root cause work goes on, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## CAP-038

Why: NASA dates the report 31 January 1973; 1975 was the catalogue year. Read from the record page, not the full report.

- `year`
  - was: 1975
  - now: 1973

## CAP-041

Why: Quote and date match. Motor-run is not in the report; removed.

- `subtype`
  - was: Motor-run capacitor (240 V)
  - now: Capacitor on an air blower (240 V, type not stated)

## CAP-042

Why: OSHA does not allow automated reading of this record. Motor-run is not in the quote; removed.

- `subtype`
  - was: Motor-run capacitor (277 V)
  - now: Motor capacitor (277 V, type not stated)

## CAP-043

Why: Quote matches. Inspection opened August 1999, so n.d. becomes 1999.

- `subtype`
  - was: Dual motor capacitor (up to 485 V stored)
  - now: Dual motor capacitor (up to 485 V stored, type not stated)
- `year`
  - was: n.d.
  - now: 1999

## CAP-044

Why: Read on the matching inspection page. The electrician died; added.

- `event_summary`
  - was: Electrician installing a new capacitor in a capacitor bank that was not de-energised; shock and cardiac arrest
  - now: Electrician installing a new capacitor in a capacitor bank that was not de-energised; shock and cardiac arrest; died

## CAP-048

Why: Alert issued April 2018, so n.d. becomes 2018. Hours in service added.

- `year`
  - was: n.d.
  - now: 2018
- `event_summary`
  - was: NT WorkSafe safety alert: explosion in a capacitor of an old power factor correction assembly; cascade failure and fire
  - now: NT WorkSafe safety alert, factory in Darwin: explosion in a capacitor of a power factor correction assembly installed in 1999; 150,000 hours in use against a rated 130,000; cascade failure and fire

## PWR-003

Why: The quote was only the title. The report names the B phase bushing; quote and failure mode corrected.

- `failure_mode`
  - was: Fault on main transformer -> reactor trip
  - now: High voltage bushing failure -> fault -> reactor trip
- `event_summary`
  - was: Comanche Peak 2: reactor trip due to fault on main transformer 2MT1; fire suppression in 19 minutes
  - now: Comanche Peak 2: reactor trip after the B phase high voltage bushing of main transformer 2MT1 failed; fire out in 19 minutes
- `report_phrase`
  - was: Reactor Trip Due To Fault On Main Transformer 2MT1
  - now: The cause of this event was failure of the 2MT1 "B" phase high voltage bushing.

## PWR-005

Why: The notice was corrected the same day: the transformer did not explode and is intact. The notice was then retracted. CAUSE becomes CLEARED.

- `failure_mode`
  - was: Explosion and fire; loss of offsite power
  - now: Transformer intact; fault was in the 12 kV bus on its low voltage side
- `event_summary`
  - was: Auxiliary transformer explosion and fire; loss of offsite power; automatic trip of Unit 1; Unusual Event declared
  - now: Diablo Canyon 1: first reported as an auxiliary transformer explosion and fire; corrected the same day (the transformer did not explode; an electrical fault on its low voltage side damaged the 12 kV buswork); event notification later retracted
- `evidence`
  - was: CAUSE
  - now: CLEARED
- `report_phrase`
  - was: UNUSUAL EVENT DUE TO AUXILIARY TRANSFORMER EXPLOSION & FIRE; LOSS OF OFFSITE POWER
  - now: Auxiliary transformer #1-1 did not explode and is intact.

## PWR-006

Why: Quote and date match. Plant added; cause of the fire is not given.

- `event_summary`
  - was: Main transformer fire lasting longer than 10 minutes; load rejection and automatic reactor scram; Unusual Event declared
  - now: Vermont Yankee: main transformer fire lasting longer than 10 minutes; load rejection and automatic reactor scram; Unusual Event declared; cause of the fire not given

## PWR-007

Why: The report says the bushing is suspected; the row said caused. Quote and plant corrected.

- `event_summary`
  - was: B phase main transformer failure; oil fire in the transformer area; caused by output bushing fault
  - now: North Anna 2: B phase main transformer failure; oil fire in the transformer area; output bushing fault suspected, not confirmed
- `report_phrase`
  - was: failure of B phase main transformer caused oil originated fire in transformer area ... Caused by output bushing fault
  - now: A fault in the transformer output bushing is suspected as the cause of the failure.

## PWR-008

Why: Report number was the NRC file number; the notice is PNO-II-00-039.

- `source`
  - was: NRC event report
  - now: NRC PNO
- `report_id`
  - was: ML003752926
  - now: PNO-II-00-039

## PWR-011

Why: The full sentence puts the cause on fuse sizing. CAUSE becomes FAILURE FOUND; quote completed.

- `failure_mode`
  - was: Fault between primary and secondary winding -> arc flash
  - now: Fuses not sized for the short circuit -> primary to secondary winding fault -> arc flash
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `report_phrase`
  - was: a short circuit ... the fault between the primary and secondary winding of the transformer may not have developed
  - now: the fuses would have been sized to melt/blow at the short-circuit current, and the fault between the primary and secondary winding of the transformer may not have developed

## PWR-012

Why: Probable cause names the pump and the breakers. CAUSE becomes FAILURE FOUND.

- `failure_mode`
  - was: Overheating -> fire
  - now: Pump fault and breakers that did not trip -> transformer overheated -> fire
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Well B-12 ESP: 480 VAC transformer on the pump's VSD unit overheated and caught fire; breaker did not trip
  - now: Well B-12 ESP: operator believes the pump grounded out and the breakers did not trip; the 480 VAC transformer on the pump's VSD unit overheated and caught fire

## PWR-014

Why: Report: the cause of the explosion was internal failure. HAZARD becomes CAUSE. 1992 is the year the inspection opened.

- `evidence`
  - was: HAZARD
  - now: CAUSE

## PWR-020

Why: Quote and date match. What failed is not the transformer; subtype corrected, label kept.

- `subtype`
  - was: Network protector / transformer (2,000 kVA)
  - now: Network protector connected to a 2,000 kVA transformer (transformer not named as failed)

## PWR-024

Why: Read in the agency file. Same report as DIO-014. The link went to a third-party copy; changed to the NTSB file.

- `url`
  - was: https://www.circumflight.com/ntsb/pre2008/20001211X15478
  - now: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/33123/pdf

## PWR-025

Why: The diode worked when tested; its solder joint failed. Failure mode and summary corrected.

- `failure_mode`
  - was: Open circuit (solder joint failure)
  - now: Open circuit (solder joint failed; diode itself worked)
- `event_summary`
  - was: Piper PA46: diode between left main bus breaker and main bus had a separated flag terminal (solder joint failed in overstress); electrical failure; gear-up landing
  - now: Piper PA46: solder joint between a diode and its flag terminal failed in overstress and opened the circuit between the left main bus breaker and the main bus; the diode still worked when tested; electrical failure; gear-up landing

## PWR-027

Why: Quote and date match. Plant and the undetermined cause added.

- `event_summary`
  - was: Reactor trip on loss of Unit 1 red instrument bus; investigation found three failed (shorted) diodes and blown fuses in the inverter
  - now: Point Beach 1: reactor trip on loss of the red instrument bus; investigation found three failed (shorted) diodes and blown fuses in the inverter; why the diodes failed was not determined

## PWR-029

Why: Report: cause could not be conclusively determined. CAUSE becomes FAILURE FOUND. A capacitor shorted as well, so it bears on both families. Report number not legible in the scan.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Critical control room power inverter failed; shorted diode, shorted capacitor and two blown fuses; momentary loss of 120 V regulated power
  - now: D.C. Cook 1: critical control room power inverter failed; shorted diode, shorted capacitor and two blown fuses; cause could not be conclusively determined

## PWR-032

Why: The diode did not cause the loss of offsite power. Failure mode and summary corrected.

- `failure_mode`
  - was: Failed power diode -> EDG failure -> loss of offsite power
  - now: Failed power diode -> EDG could not carry load
- `event_summary`
  - was: Palo Verde: loss of offsite power and reactor trip; Unit 2 EDG failed to carry load; failed power diode on the in-service rectifier
  - now: Palo Verde: a line insulator fault and a relay that did not operate caused the loss of offsite power; separately, the Unit 2 A diesel generator could not carry load because a power diode in its rectifier bridge had failed

## PWR-034

Why: Root cause is the control board. CAUSE becomes FAILURE FOUND. The quote was not in the report; replaced.

- `failure_mode`
  - was: Shorted SCR -> inverter failure
  - now: Inverter control board failure -> inverter failure (shorted SCR found)
- `event_summary`
  - was: ECCS Division I instrumentation inoperable; cleared fuse, shorted SCR and failed inverter control board in the ECCS Division I ATU inverter
  - now: Browns Ferry 3: ECCS Division I instrumentation inoperable; cleared fuse, shorted SCR and failed inverter control board found; root cause given as the control board
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `report_phrase`
  - was: Cleared fuse, shorted SCR & failed inverter control board was replaced in ECCS Division I ATU Inverter.
  - now: a shorted silicon control rectifier

## PWR-037

Why: Quote matches. Mostly diesel trucks, which the row left out; summary corrected.

- `event_summary`
  - was: Dodge Charger police package 2011-2014: alternator diode thermal fatigue; no output, reduced output or fully shorted to ground; ~74,800 vehicles
  - now: RAM 2500 to 5500 diesel trucks (2007 to 2013) and Dodge Charger police package (2011 to 2014) with 220 A alternators: diode thermal fatigue; no output, reduced output or fully shorted to ground; ~74,800 vehicles

## PWR-041

Why: Probable cause is the landing gear, with electrical failure as a factor. CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Piper PA-32R-300: postaccident examination revealed the voltage regulator failed, leading to loss of electrical power
  - now: Piper PA-32R-300: probable cause was an unlocked landing gear, with an electrical system failure as a factor; the voltage regulator was found failed

## PWR-043

Why: The report findings list the voltage regulator as failed. FAILURE FOUND becomes CAUSE; quote replaced with a clearer one.

- `evidence`
  - was: FAILURE FOUND
  - now: CAUSE
- `failure_mode`
  - was: Discrepancies in both regulators -> total electrical failure
  - now: Both regulators failed -> total electrical failure
- `report_phrase`
  - was: discrepancies with the left alternator, both voltage regulators, and the right alternator out sensor
  - now: Both the left and right regulators tested bad and they would not regulate the voltage.

## PWR-045

Why: Read in the agency file. Quote matches. The regulator itself is not reported failed; subtype corrected.

- `subtype`
  - was: Voltage regulator (generator output)
  - now: Output connection at the generator voltage regulator

## PWR-046

Why: Read in the agency file. Quote matches. Probable cause is the decision to land; the regulator is a factor, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## PWR-047

Why: Read in the agency file. The report says the reason for the surge could not be determined. Subtype, failure mode, summary and quote corrected. CONTEXT is right.

- `subtype`
  - was: Voltage regulator (faulty)
  - now: Voltage regulator (suspected, never tested)
- `failure_mode`
  - was: Power surge -> avionics damage
  - now: Power surge, reason not determined -> avionics damage
- `event_summary`
  - was: Smoke in cockpit reported; postaccident testing consistent with a power surge due to a faulty voltage regulator
  - now: Piper PA-24-250, Tyler: sparks and smoke behind the instrument panel after a jump start; damage to the avionics fitted a power surge; the wreck was disposed of before the generator and regulator could be tested; landing gear collapsed on landing
- `report_phrase`
  - was: consistent with a power surge due to a faulty voltage regulator
  - now: consistent with a power surge due to a faulty voltage regulator, but since the generator and voltage regulator were not tested the definitive reason could not be determined

## PWR-049

Why: Quote matches. Plant and the two transistors added. Also a potentiometer case for the resistor table.

- `event_summary`
  - was: Manual voltage regulator failed (arc at potentiometer wire) causing generator overexcitation, turbine trip and reactor scram
  - now: Brunswick 1: while the automatic regulator was being checked, an arc at a potentiometer wire damaged two transistors on the manual voltage regulator board; generator overexcitation, turbine trip and reactor scram

## PWR-055

Why: The quote was only the title. The report names new communication boards; quote and summary corrected.

- `event_summary`
  - was: Fermi 2: automatic voltage regulator failure led to automatic reactor shutdown
  - now: Fermi 2: automatic voltage regulator tripped after new communication boards proved incompatible with the original design; automatic reactor shutdown
- `report_phrase`
  - was: Automatic Reactor Shutdown Due To Automatic Voltage Regulator Failure
  - now: The apparent cause was an incompatibility of new ARCnet communication circuit boards with the original system design.

## PWR-057

Why: Quote matches. Maker and models added.

- `event_summary`
  - was: Technical service bulletin: alternator voltage regulator can sporadically fail causing electrical system overvoltage; high-voltage protection deactivates displays
  - now: Audi service bulletin (2009 to 2012 models): alternator voltage regulator can sporadically fail causing electrical system overvoltage; high-voltage protection deactivates displays

## RES-009

Why: Quote and date match. The report calls it wire-wound; group corrected.

- `subtype`
  - was: Resistor (inverter, cabin door seal pump)
  - now: Wire-wound resistor (inverter, cabin door seal pump)

## RES-010

Why: Probable cause is the pump shaft. CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Electric boost pump would not operate on the low-boost switch setting due to a malfunctioning resistor
  - now: Electric boost pump would not run on the low-boost setting because its resistor was open; probable cause of the engine power loss was air entering through a worn pump shaft

## RES-011

Why: The event was 12 November 2021, not 2022.

- `year`
  - was: 2022
  - now: 2021
- `event_summary`
  - was: At least two resistors in the torque monitoring circuitry exhibited damage or evidence of sulphuration
  - now: Beech F33A: autopilot pitch servo actuator failed internally; at least two resistors in its torque monitoring circuitry exhibited damage or evidence of sulphuration

## RES-012

Why: Probable cause is the card design. CAUSE becomes FAILURE FOUND, same as CAP-001. Quote made word for word.

- `failure_mode`
  - was: Overheated wire-wound resistor -> open flame
  - now: Card short -> overheated wire-wound resistor -> open flame
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Cirrus SF50: after an input capacitor short, the wire-wound current-limiting resistor kept heating and produced an open flame that consumed the cabin; thick-film type would self-extinguish
  - now: Cirrus SF50: after a short at the input filter capacitors or reference diode, the wire-wound current-limiting resistor kept heating and produced an open flame that consumed the cabin; probable cause was the card design; same report as CAP-001
- `report_phrase`
  - was: the wire wound resistor would continue to produce heat and eventually an open flame
  - now: the wirewound resistor would continue to produce heat

## RES-014

Why: The incident was 3 October 2022 and its number is II-1447197-2022; the row said 2020.

- `report_id`
  - was: II-1447197-20
  - now: II-1447197-2022
- `year`
  - was: 2020
  - now: 2022

## RES-016

Why: The quote was a general statement; replaced with the one on the Hubble part. 1999 is the catalogue year.

- `report_phrase`
  - was: open circuit failures of individual elements in thin film resistor networks have been attributed to electrostatic discharge (ESD) effects
  - now: We concluded that we had experienced an ESD event on the Hubble hybrid.

## RES-020

Why: Quote made word for word. Date matches.

- `report_phrase`
  - was: Oxidation and/or corrosion built up on potentiometers
  - now: Oxidation and/or corrosion built up on the potentiometers, which caused the oscillations.

## RES-021

Why: Quote replaced with the letter wording. Date matches.

- `report_phrase`
  - was: Caused by shifted slide wire on feedback potentiometer.
  - now: the slide wire on the feedback potentiometer had shifted

## RES-023

Why: Quote matches. Nothing failed in service, so FAILURE FOUND becomes DEFECT ONLY.

- `evidence`
  - was: FAILURE FOUND
  - now: DEFECT ONLY

## RES-024

Why: Report number is AEOD/T409; the failures were in July 1983.

- `report_id`
  - was: ML20092C685
  - now: AEOD/T409
- `year`
  - was: n.d.
  - now: 1983

## RES-026

Why: Read in a journalists copy of the Australian regulator entry. Regulator number and 2015 date taken from it.

- `report_id`
  - was: HCU 30 (Maquet)
  - now: TGA RC-2015-RN-01088-1
- `year`
  - was: 2016
  - now: 2015

## RES-028

Why: Inspected September 1974, decided April 1977. Docket numbers added; quote not seen word for word, substance matches.

- `report_id`
  - was: United States Steel Corp.
  - now: OSHRC 10825 and 10849
- `year`
  - was: n.d.
  - now: 1974

## DIO-002

Why: Quote and date match. Operator action named as the cause of the shutdown; added. Same number as CAP-026, different plant.

- `event_summary`
  - was: Davis-Besse 1: loss of power to essential 120 V AC bus Y4; YV4 inverter failed due to zener diode and resistor failure in its logic power supply circuit board
  - now: Davis-Besse 1: loss of power to essential 120 V AC bus Y4; YV4 inverter failed due to zener diode and resistor failure in its logic power supply circuit board; the report puts the reactor shutdown itself on an operator opening a breaker while the bus was down

## DIO-009

Why: The link is a conference paper. The NRC team report says the zeners conducted on excess voltage; no diode is reported failed. CAUSE becomes CONTEXT. See autopsy 2.

- `source`
  - was: NRC report (Oconee)
  - now: Conference paper in NRC files (Oconee)
- `failure_mode`
  - was: Zener diodes pass spurious signals -> loss of offsite power
  - now: Zener diodes conducted on overvoltage as built -> loss of offsite power
- `event_summary`
  - was: Oconee 2: battery charger without battery produced up to 200 VDC; breaker failure relay zener diodes passed spurious signals, tripping both 230 kV switchyard buses; reactor trip
  - now: Oconee 2: a failing battery charger, in service with no battery connected, put out 70 to 215 VDC; zener diodes in the breaker failure circuits conducted and tripped both 230 kV switchyard buses; reactor trip; no diode is reported failed
- `evidence`
  - was: CAUSE
  - now: CONTEXT

## DIO-010

Why: Quote and date match. Probable cause names the control unit, not the diode, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## DIO-013

Why: The report starts with the lug; maker tests show a loose wire there makes CR17 fail. The report calls CR17 a zener. See autopsy 4.

- `subtype`
  - was: GCU diode CR17
  - now: Zener diode CR17 (generator control unit)
- `failure_mode`
  - was: Shorted diode -> overvoltage -> second generator failure
  - now: Generator wire lug failed -> CR17 shorted -> overvoltage -> reset -> second generator failed
- `event_summary`
  - was: ATR-42-300, Fort Myers: No. 1 generator failed; reset attempt exposed No. 2 generator to overvoltage caused by shorted No. 1 GCU diode CR17; total loss of electrical power
  - now: ATR-42-300: an improperly installed field excitation wire lug failed on the No. 1 generator; diode CR17 in its control unit was found shorted; the reset attempt put overvoltage on the No. 2 generator; total loss of electrical power

## DIO-015

Why: Same report as PWR-025: the diode worked when tested.

- `failure_mode`
  - was: Open circuit (solder joint failure)
  - now: Open circuit (solder joint failed; diode itself worked)

## DIO-020

Why: The letter says may contain and confirms no failure, so CAUSE becomes DEFECT ONLY.

- `evidence`
  - was: CAUSE
  - now: DEFECT ONLY

## DIO-021

Why: Read whole on the NASA lessons site. It matches: a ground test unit of the GLAS laser, not flight hardware. Link changed to the source.

- `url`
  - was: http://m.mydoc123.com/p-1018634.html
  - now: https://llis.nasa.gov/lesson/989

## DIO-024

Why: A paper on many units, not one event, so CAUSE becomes STUDY.

- `evidence`
  - was: CAUSE
  - now: STUDY

## DIO-026

Why: Read whole on the NASA lessons site. The photodiode is not what failed. A reversed capacitor did it. Belongs beside the capacitor table.

- `failure_mode`
  - was: Electrical failure of APD detector assembly
  - now: Tantalum capacitor fitted backwards, as drawn -> detector assembly failed
- `event_summary`
  - was: CALIPSO: lessons-learned entry on electrical failure of the avalanche photodiode (APD) detector assembly
  - now: CALIPSO avalanche photodiode detector assembly failed in satellite thermal vacuum test: a polarized tantalum capacitor was fitted in reverse because the drawing showed it that way; quality checks passed it because it matched the drawing
- `report_phrase`
  - was: CALIPSO Avalanche Photodiode (APD) Detector Assembly Electrical Failure
  - now: A tantalum polarized capacitor was installed, improperly, such that it was reverse biased.
- `url`
  - was: https://orochem.org/6009417.html
  - now: https://llis.nasa.gov/lesson/1840

## TRN-002

Why: Read in the agency file. Quote matches. Three faults in one system, and signs of hydroplaning. Probable cause is the inspection that missed them. Failure mode and summary corrected.

- `failure_mode`
  - was: Open transistor -> skid detect circuit inoperative -> runway overrun
  - now: Open transistor -> skid detect circuit inoperative (one of three faults in the system)
- `event_summary`
  - was: Boeing 737-247, Atlanta: anti-skid control unit left inboard skid detect circuit inoperative due to an open Q24 transistor; braking lost; runway overrun
  - now: Boeing 737-247, Atlanta: all braking lost on landing, runway overrun; the left inboard skid detect circuit had an open Q24 transistor, brake lines were crossed and wheel sensor wires were crossed; a system test two weeks before had missed all of it

## TRN-003

Why: Read in the agency file. Quote matches. The balloon hit power lines; the report blames no part. FAILURE FOUND becomes CONTEXT; summary corrected. The event was 5 October 1998.

- `evidence`
  - was: FAILURE FOUND
  - now: CONTEXT
- `year`
  - was: 1999
  - now: 1998
- `event_summary`
  - was: Temperature sensor unit in the upper part of the envelope had one transistor melted and fragmented; pyrometer wire melted and burned
  - now: Cameron A-250 balloon, Albuquerque: it hit power transmission wires, with sparking; afterward the temperature sensor unit in the envelope had one transistor melted and fragmented, and about 10 feet of pyrometer wire was melted and burned

## TRN-004

Why: The letter names no failed part, so FAILURE FOUND becomes DEFECT ONLY. Accident named.

- `evidence`
  - was: FAILURE FOUND
  - now: DEFECT ONLY
- `event_summary`
  - was: Track circuit module transmitter: a spurious high-frequency modulated signal was created by parasitic oscillation from the power output transistors; mimicked a valid track circuit signal
  - now: Washington Metrorail collision near Fort Totten, 22 June 2009: a spurious signal from parasitic oscillation in the track circuit transmitter output transistors mimicked a valid track circuit signal; no part is reported failed

## TRN-009

Why: The letter says inadequately soldered; added. TRN-011 is the follow-up recall on the same models.

- `failure_mode`
  - was: Transistors damaged under high-load driving -> fail-safe
  - now: Inadequately soldered transistors overheated under high load -> fail-safe

## TRN-010

Why: Read in the agency file. It is a scan, read as pictures. The quote joined two sentences; replaced. The maker found damaged transistors, could not repeat the damage for over a year, and then traced it to its control software.

- `report_phrase`
  - was: damaged IGBT(s) ... the hybrid system could shut down
  - now: excessive thermal stress could be exerted on IGBT's during high-load driving due to certain characteristics of the software used to control the boost converter, causing the IGBT to slightly deform and eventually become damaged
- `event_summary`
  - was: Toyota Prius: inverter IPM IGBT damage; hybrid system may shut down or enter fail-safe; inverter replaced or software updated
  - now: Toyota Prius: control software overheated transistors in the inverter boost converter under high load; the car goes into fail-safe mode or, rarely, the hybrid system shuts down; repair is new software, and a new inverter if the transistor has already failed

## TRN-018

Why: Quote matches. A laboratory study, not an event, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## TRN-019

Why: The publisher page came back empty. A test study by its own title, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## TRN-021

Why: The site put up a robot check, so it was left. A study by its own wording: FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## TRN-023

Why: Probable cause field reads: Internal component failure. Buss Insulator. CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `failure_mode`
  - was: SCR failure -> arc flash fire
  - now: Buss insulator failure in the SCR cabinet -> arc flash fire
- `event_summary`
  - was: Shell Perdido Spar: arc flash fire in the SCR house when a silicon controlled rectifier failed; cement unit panel lost power; well secured in 4 minutes
  - now: Shell Perdido Spar: arc flash fire in the SCR house; the report says an SCR failed and gives the probable cause as a buss insulator in SCR cabinet 1; cement unit panel lost power; well secured in 4 minutes

## IND-002

Why: Read in the agency file. Quote matches. Probable cause names the ignition system, not the coils, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## IND-005

Why: Quote and date match. Probable cause names the ignition system, an air leak and a stall, not the coil, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## IND-006

Why: Read in the agency file. The coil is not reported failed; its lead came off. Two words of the quote corrected.

- `report_phrase`
  - was: 1 electronic ignition lead was loose and detached from the ignition coil ... the ignition coil package mount bolt was loose
  - now: the No. 1 electronic ignition lead was loose and detached from the ignition coil ... the ignition coil package mount bolt was loose

## IND-008

Why: Quote sense and date match. The report puts the root cause on the surge suppressor, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `failure_mode`
  - was: Overload -> windings burned and faulted -> reactor trip
  - now: Surge suppressor in the voltage regulator failed -> transformer overloaded -> windings burned and faulted -> reactor trip

## IND-010

Why: The third-party copy could not be opened. NASA own copy was found and the link changed to it, but the file could not be read here. A survey by its own title, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `url`
  - was: https://docsbay.net/doc/976088/characterizing-space-flight-inductors-and-transformer-failures
  - now: https://nepp.nasa.gov/docuploads/1ED6EB25-761D-457F-BF9FCA03EDB203F6/Paper-Failure%20Studies-Final%20Paper.DOC

## IND-011

Why: The document is a Skylab lessons report of August 1974. The quote joined separate table cells; replaced.

- `report_id`
  - was: 19750002054
  - now: NASA TM X-64853 (NTRS 19750002054)
- `year`
  - was: 1975
  - now: 1974
- `failure_mode`
  - was: Cracked and open from bonding / conformal coating thermal shock
  - now: Cracked and open from mechanical stress caused by thermal shock
- `event_summary`
  - was: NASA failure summary: inductors cracked and open, caused by mechanical stress from bonding or conformal coating and thermal shock
  - now: NASA Marshall summary of Skylab electrical problems: inductors cracked and open; cause given as mechanical stress on the inductor body caused by thermal shock; remarks warn against improper bonding or conformal coating
- `report_phrase`
  - was: Inductors cracked and open ... caused by improper bonding or conformal coating. Also, verify thermal shock.
  - now: Mechanical stress on inductor body caused by thermal shock.

## IND-012

Why: The quote is in the owner notice, not in the linked statement; link changed. No document read names a capacitor.

- `event_summary`
  - was: Honda 2015 Fit: plug-top ignition coils may degrade; noise-suppression capacitors inside the coils may degrade, wires may overheat and melt; engine may stall
  - now: Honda 2015 Fit: wires inside the plug-top ignition coils may overheat and melt; engine may stall; the maker told dealers the noise suppressor in the coil is prone to damage from electrical arcing; 17,796 vehicles
- `url`
  - was: https://static.nhtsa.gov/odi/rcl/2015/RMISC-15V559-6032.pdf
  - now: https://static.nhtsa.gov/odi/rcl/2015/RCRN-15V559-5697.pdf

## CON-001

Why: Read in the agency file. Quote matches. A passenger reported flames; the flight attendant did not see any. A factor was improper installation. Summary corrected.

- `event_summary`
  - was: MD-88, Atlanta: cannon plug connector adjacent to the light assembly shorted; pins in the mating halves damaged; flames from overhead area; emergency landing
  - now: MD-88, Atlanta: a passenger reported flames from the overhead area; the flight attendant used an extinguisher and did not report seeing flames; a cannon plug connector next to the light assembly had shorted; damaged pins in its mating halves looked like an earlier mating attempt; emergency landing

## CON-002

Why: Read in the agency file. Quote matches. Probable cause is the crew flying with a known fault and rejecting the takeoff late; the connector is a contributing factor, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Cessna 560XL, Wheeling: aft fairing feedthru connector pin Y unseated (pushed back) about 0.100 in; arcing marks; horizontal stabilizer could not be repositioned; runway overrun
  - now: Cessna 560XL, Wheeling: pin in the aft fairing feedthru connector unseated (pushed back), with arcing marks; horizontal stabilizer could not be repositioned; two warnings came on and the crew went ahead; the takeoff was rejected late and the aircraft ran off the runway

## CON-005

Why: Read in the agency file. Quote matches. Probable cause is maintenance not following the manual, so CAUSE becomes FAILURE FOUND. The event was 8 November 1998. The name Chandler is not in the report; removed.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `year`
  - was: 1999
  - now: 1998
- `event_summary`
  - was: Chandler CCU: motherboard power input connector pins (J4) blackened and melted; excessive current vaporised pins, hot gases escaped and ignited mylar insulation blanket
  - now: MD-11, Atlanta: a cargo roller was removed and its plug left on the floor with the circuit breaker closed; loading cut its wires; the short drove excess current through the power input pins (J4) of the cargo control unit; the pins vaporised, and hot gas lit the insulation blanket behind it

## CON-006

Why: Read in the agency file. Quote matches. The missing shield is a contributing cause; added.

- `event_summary`
  - was: DC-9-32, Atlanta: lavatory rinse fluid leaked onto electrical connectors at the FS 237 disconnect panel; pin-to-pin shorts; fire; emergency evacuation
  - now: DC-9-32, Atlanta: lavatory rinse fluid leaked onto electrical connectors at the FS 237 disconnect panel, whose drip shield was missing; pin-to-pin shorts; fire; emergency evacuation

## CON-007

Why: Quote and date match. Root cause is the choice of insert material. Report number added.

- `report_id`
  - was: ML003698894
  - now: LER 99-006-01 (ML003698894)

## CON-010

Why: Matches. No circuit had failed, so FAILURE FOUND becomes DEFECT ONLY.

- `evidence`
  - was: FAILURE FOUND
  - now: DEFECT ONLY

## CON-011

Why: Quote matches. These are laboratory steam tests, not plant failures; corrosion is not in the text read.

- `failure_mode`
  - was: Boot seal leakage -> pin back corrosion
  - now: Boot seal leakage -> pin backs exposed (laboratory steam test)

## CON-012

Why: Title and number match. The part of the file with the percentages could not be read. A survey, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## CON-013

Why: The publisher page came back empty. A survey by its summary, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## CON-014

Why: Read whole on the NASA lessons site. Quote matches. There is one test behind it, but the lesson is general, so FAILURE FOUND becomes STUDY.

- `event_summary`
  - was: NASA lesson: frequent mating/demating of electrical connectors often results in bent pins; use connector savers or intermediate connectors
  - now: NASA lesson 316, from a flight experiment test: connector pins were damaged by too much mating and demating; use connector savers or intermediate connectors

## CON-015

Why: Read whole on the NASA lessons site. Quote matches. Many cases, 1960 to 1975, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## CON-016

Why: Read whole on the NASA lessons site. Quote matches. The page is titled Magellan Battery Fire: the same event as CON-018, told by another NASA center.

- `year`
  - was: n.d.
  - now: 1989
- `event_summary`
  - was: NASA lesson 386: mismated connectors made contact between at least two pins and caused a short and damage; connection had to be made with no direct visual access
  - now: Magellan battery fire at Kennedy Space Center before launch: a technician connecting a test battery touched it to the wrong harness connector; pins made contact before the keys lined up; the short destroyed the battery, its harness and the flight connector. Same event as CON-018; 1989 is the year of the board report

## CON-019

Why: Read whole on the NASA lessons site. Quote matches. The sensors were blamed first and were healthy. Two NASA papers date the trace to December 2007.

- `event_summary`
  - was: STS-114 external tank: loss of wet/dry indication of low level cut-off sensors traced to the feedthrough connector; moist air froze when the tank was filled; connection lost on chilling
  - now: Space Shuttle external tank low level cut-off sensors kept losing their wet/dry signal, from STS-114 on; the sensors were blamed and improved, and the fault kept coming back; it was traced to the feedthrough connector, where moist air froze and the pins lost contact as they chilled; other NASA papers date the trace to after STS-122, December 2007

## CON-021

Why: Quote matches. A review of many cases, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## CON-027

Why: Count matches. The quoted words were not on the page linked; replaced.

- `report_phrase`
  - was: water ingress into the connector housing, which has led to corrosion on the connector pins
  - now: Water may damage the electrical connectors between the engine bay and front bumper cable harnesses.

## CON-029

Why: The quote is real, but the root cause is a leaking check valve, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `failure_mode`
  - was: Parted wire in multi-pin connector -> BOP released
  - now: Leaking check valve in the lock circuit -> connector released; parted wire at the multi-pin connector also found
- `event_summary`
  - was: Noble Clyde Boudreaux, 2008: BOP stack released from LMRP and fell 1400 ft; parted wire associated with the multi-pin connector for the lock mechanism; corrosion and contaminated dielectric fluid also found
  - now: Noble Clyde Boudreaux, 2008: BOP stack released from the LMRP and fell 1400 ft; the report gives the root cause as a leaking pilot-operated check valve in the locking circuit; a parted wire at the multi-pin connector, corrosion on two of four connectors and contaminated dielectric fluid were also found

## CON-031

Why: The quote was about a maker bulletin; replaced with the probable cause. No connector is reported failed, so CAUSE becomes CONTEXT.

- `evidence`
  - was: CAUSE
  - now: CONTEXT
- `report_phrase`
  - was: GE/Hydril released Engineering Bulletin (EB) 11-011 addressing the issue of ribbon cables and Molex connectors causing an EDS when physically disturbed inside the panel
  - now: The troubleshooting techniques of pushing and pulling wires/cables in the panel caused a voltage drop in the solid state relay computer board.

## SEN-003

Why: Quote matches. Event was 20 October 2002. Probable cause names the handling of the stall, so CAUSE becomes FAILURE FOUND.

- `year`
  - was: 2003
  - now: 2002
- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## SEN-004

Why: The linked file has no readable text; the same report on the FAA site was read. The heater switches were off, so the probes were fed ice they had no heat to clear.

- `failure_mode`
  - was: Ice blocking pressure inlet ports -> airspeed aberrations
  - now: Pitot heaters not switched on -> ice blocked the heads -> false airspeed
- `event_summary`
  - was: Northwest Flight 6231 (Boeing 727): ice formed around the pitot heads and closed the drain holes and pressure inlet ports; airspeed aberrations
  - now: Northwest Flight 6231 (Boeing 727): the pitot heater switches were off during the flight; ice blocked the pitot heads and gave falsely high airspeed; the crew reacted to it and the aircraft stalled
- `url`
  - was: https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR7513.pdf
  - now: https://www.faa.gov/sites/faa.gov/files/2022-11/NWA6231_Accident_Report.pdf

## SEN-005

Why: Quote matches, but it is one side. Only part of the Ethiopian report could be read: it says the sensor heater lost power. Its findings pages were out of reach; the rest of its position is taken from the NTSB letter. CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `failure_mode`
  - was: Vane separation (foreign object impact) -> erroneous AOA output
  - now: Erroneous AOA output; two authorities disagree on why
- `event_summary`
  - was: Ethiopian 302 (737 MAX): NTSB response - erroneous AOA sensor output caused by separation of the AOA vane due to impact with a foreign object, most likely a bird
  - now: Ethiopian 302 (737 MAX): the left angle-of-attack sensor gave false readings. The NTSB says the vane separated after hitting a foreign object, most likely a bird. By the NTSB account, the Ethiopian report says electrical problems made the sensor heater fail

## SEN-019

Why: Quote matches. The report number is 86-005-00, event 18 March 1986.

- `report_id`
  - was: 85-005-00
  - now: 86-005-00

## SEN-020

Why: Quote matches. The report says the cause was still being looked into, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## SEN-021

Why: Quote matches. A report over many units, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## SEN-022

Why: Read whole on the NASA lessons site. Quote matches. Many failures, so FAILURE FOUND becomes STUDY. Link changed to the source.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `url`
  - was: https://standards.globalspec.com/std/1222819/nasa-llis-1581
  - now: https://llis.nasa.gov/lesson/1581

## SEN-023

Why: Read whole on the NASA lessons site. The quote was only the title; replaced, and the mechanism added. Link changed to the source.

- `failure_mode`
  - was: Transducer failure
  - now: Silicone fill oil reacted with the oxidiser -> transducer exploded
- `event_summary`
  - was: NASA LLIS 1380: lesson on the failure of a Druck pressure transducer, model PDCR 130/W/C
  - now: NASA White Sands, 25 March 2003: a pressure transducer in nitrogen tetroxide service burst at its weld and released the oxidiser into the test cell; residue shows its silicone fill oil had reacted with the oxidiser into shock-sensitive compounds
- `report_phrase`
  - was: Druck Pressure Transducer, Model No. PDCR 130/W/C, Failure
  - now: a pressure transducer catastrophically failed in an explosion
- `url`
  - was: https://kpt-bj.com/reg-nasa-llis-1380-2003-lessons-learned-druck-pressure-transducer-model-no-pdcr-130-w-c-failure-6009301.html
  - now: https://llis.nasa.gov/lesson/1380

## SEN-024

Why: Quote matches. A survey, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## SEN-025

Why: Quote matches. The paper gives the cause; added. 2018 was the year of the paper; STS-91 flew in 1998 (general knowledge, not in the paper).

- `year`
  - was: 2018
  - now: 1998
- `failure_mode`
  - was: Sensor froze during ascent
  - now: Leftover viton from a test plug -> sensor reading stuck during ascent
- `event_summary`
  - was: STS-91: main engine combustion chamber pressure sensor froze during ascent, risking a return-to-launch-site abort or catastrophic engine failure
  - now: STS-91: a main engine combustion chamber pressure sensor froze during ascent; traced to a piece of viton from a test plug left in after a propulsion leak check; risked a return-to-launch-site abort or a catastrophic engine failure

## SEN-026

Why: Quote matches. Five sensors and one tape recorder failed; the report is dated August 1973. Several events, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: 1974
  - now: 1973
- `report_id`
  - was: Apollo CSM instrumentation
  - now: NASA TN D-7374
- `event_summary`
  - was: Apollo CSM instrumentation: six flight failures (Apollo 7-11) including thermocouple read zero, temperature drifted 6%, pressure failed at lift-off; probably open connections
  - now: Apollo CSM instrumentation: six flight failures on Apollo 7 to 10, five of them sensors and one a tape recorder; three sensors failed completely, probably from open connections; two drifted, probably from a resistor or other component changing value

## SEN-031

Why: Quote and count match. The part at fault is a connector, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## SEN-032

Why: Quote matches. No failure is reported, so CAUSE becomes DEFECT ONLY.

- `evidence`
  - was: CAUSE
  - now: DEFECT ONLY

## SEN-033

Why: The quote was only a title. The maker letter on the federal site was read: the failed sensors had brass bushings, not steel.

- `event_summary`
  - was: Chrysler minivans 2005-2006: front airbag crash sensors with Ultradur housings and steel bushings failed at higher rates in road-salt states; NHTSA investigation RQ09-003 led to recall 10V-008
  - now: Chrysler minivans 2005-2006: front crash sensors molded in Ultradur with brass bushings cracked, leaked and corroded in the Salt Belt; the replacement uses steel bushings; the maker filed a customer satisfaction notice, not a safety defect
- `report_phrase`
  - was: Defect investigation of front air bag crash sensor failure of Dodge vehicles
  - now: cracking, leaking, corroding and becoming inoperative in the Salt Belt
- `url`
  - was: https://www.carproblemzoo.com/docdef/invrq09003.php
  - now: https://static.nhtsa.gov/odi/rcl/2010/RCDNN-10V008-6662.pdf

## SEN-034

Why: Matches. The CSB calls it likely contributing, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## SEN-035

Why: The quote joined two passages. Company staff, not the CSB, gave silicone as the reason. The detectors also stood in another area, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `report_phrase`
  - was: the two gas detectors had failed; they had unresponsive sensors ... exposure to silicone in the production environment caused the failures
  - now: had failed; they had unresponsive sensors

## SEN-036

Why: Quote matches, dated 5 January 2018. A survey, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: n.d.
  - now: 2018

## SEN-037

Why: Quote matches. No detector is reported failed: some were bypassed and the rest were too far away. CAUSE becomes CONTEXT.

- `evidence`
  - was: CAUSE
  - now: CONTEXT
- `event_summary`
  - was: BP Atlantis 2018: high pressure gas release from sales gas meter; gas detection system did not alarm; detectors' distance from the gas skid did not sense the gas; no ESD activated
  - now: BP Atlantis 2018: gas release from a sales gas meter after seals were not installed; no alarm and no shutdown: the line-of-sight detectors had been bypassed and the point detectors were too far from the gas skid to sense it

## ELM-002

Why: Read as a third-party copy of the NTSB report. No arcing found. Probable cause names the trim system and its single-point design, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## ELM-003

Why: Matches. The event was 4 November 1984.

- `year`
  - was: 1985
  - now: 1984

## ELM-006

Why: Matches. The report number is 98-006-00. It names ELM-009 as an earlier event of the same kind at the same plant.

- `report_id`
  - was: 98-003-00
  - now: 98-006-00

## ELM-017

Why: The maker report on the federal site was read in place of the copy; it gives the reason. The quote was from the copy; replaced with the maker's own words.

- `url`
  - was: https://auto-recalls.justia.com/lucid/air/2023/23v110000/index.html
  - now: https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V110-1553.PDF
- `failure_mode`
  - was: Contact switches may open unexpectedly -> loss of drive power
  - now: Spring force overcomes magnetic holding force -> contactor opens -> loss of drive power
- `report_phrase`
  - was: The electrically activated contact switches that transfer energy to the drive motors, may unexpectedly open, cutting off power to the electric motors.
  - now: If a contactor opens unexpectedly while driving, the vehicle's electric motors will no longer be supplied power.

## ELM-018

Why: The maker report on the federal site was read in place of the copy. The relay did not fail.

- `url`
  - was: https://blog.oemdtc.com/14920/relay-control-wire-may-short-circuit-2024-ineos-grenadier/
  - now: https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V828-3531.PDF
- `report_phrase`
  - was: The relay control wire may have been trapped under the relay power cable connection fastener during assembly
  - now: the relay control wire may become trapped under the relay power cable connection nut during assembly

## ELM-020

Why: Quote matches. Bulletin number added.

- `report_id`
  - was: MC-10160679
  - now: PIT5669A (MC-10160679)

## ELM-027

Why: Quotes match. Probable cause names a delayed upgrade and untested oil, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## ELM-030

Why: Read in the agency file. Quote matches. The event was 25 November 2000. Fluid was found around the coils; the report could not say whether it contributed.

- `year`
  - was: 2001
  - now: 2000

## ELM-031

Why: Quote and date match. The report puts the cause on the installation specification.

- `failure_mode`
  - was: Debris in poppet cylinder -> valve failed to close
  - now: Valve installed so debris could fall in -> debris in poppet cylinder -> valve failed to close

## IC-001

Why: Quote sense and date match. The report says the chip most likely froze the outputs. Probable cause names the control unit, not the chip, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## IC-007

Why: Quote and date match. The report names the part on the card: a transistor, not a chip. Belongs beside the transistor table.

- `failure_mode`
  - was: Card failure -> control rods inserted -> reactor trip
  - now: Transistor on the card failed -> control rods inserted -> reactor trip

## IC-010

Why: Quote matches. Laboratory tests, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## IC-011

Why: Quote sense matches. Laboratory tests, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## IC-012

Why: Read whole on the NASA lessons site. Quote matches. A general practice guide, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## IC-013

Why: Quote matches. Laboratory tests, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## IC-014

Why: Not tried: the publisher serves an empty page for its papers here. Laboratory tests by its own words, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## IC-015

Why: The paper was not opened. Two space reference sites confirm the cause. It failed days after the July 1991 launch; 1992 was the year of the paper.

- `year`
  - was: 1992
  - now: 1991

## STO-006

Why: Quote and date match. The report blames poorly worded instructions for what the operators did next, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## STO-008

Why: Quote matches. The report only suspects the heat (about 85 F), so CAUSE becomes FAILURE FOUND. Same plant docket and trouble as STO-010.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND

## STO-009

Why: Quote matches; the scan is poor, and the plant and report number are not legible. The board failed, not the disk; failure mode corrected.

- `failure_mode`
  - was: Printed circuit board failure -> disk stop signal -> computer failed
  - now: Control circuit board failed -> disk told to stop -> computer failed; the disk is not reported failed

## STO-011

Why: Matches the NRC index entry, which is all the link holds; it does not name the plant. Relays failed; no storage part is named. Subtype corrected.

- `subtype`
  - was: Primary data logger (multiplexer)
  - now: Relays in a data logger multiplexer (no storage part named)

## STO-012

Why: Matches the NRC index entry, which is all the link holds; it does not name the plant. The cause was not found and no storage part is named, so CAUSE becomes FAILURE FOUND. Reloading it cleared the fault.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `subtype`
  - was: IBM System/7 contact data logger
  - now: IBM System/7 contact data logger (no storage part named)

## STO-013

Why: Matches the NRC index entry, which is all the link holds; it does not name the plant. The cause was not found and no storage part is named, so CAUSE becomes FAILURE FOUND. Reloading it cleared the fault.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `subtype`
  - was: IBM System/7 contact data logger
  - now: IBM System/7 contact data logger (no storage part named)

## STO-014

Why: Matches the NRC index entry, which is all the link holds; it does not name the plant. No storage part is named. Subtype corrected.

- `subtype`
  - was: Primary and secondary data loggers
  - now: Circuit board and typer in two data loggers (no storage part named)

## STO-015

Why: Quote sense matches; the scan is poor, and the plant and report number are not legible. A relay failed; no storage part is named. Subtype corrected.

- `subtype`
  - was: Data logger A/D converter (mercury-wetted relay)
  - now: Mercury-wetted relay in a data logger A/D converter (no storage part named)

## STO-017

Why: Quote matches. The paper is dated 7 April 2006. A guide covering several missions, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: 2005
  - now: 2006
- `report_id`
  - was: EEPROM guideline 2005
  - now: Guideline on commercial MNOS EEPROM, 7 April 2006

## STO-018

Why: Read whole on the NASA lessons site. Quote matches. The event was in February 2013. Erase counts and the part played by the flight software added.

- `year`
  - was: n.d.
  - now: 2013
- `event_summary`
  - was: NASA lesson 11201: a single chip in the flash memory array generated errors during erase cycles (connectivity or infant mortality); spacecraft recovered by segregating the bad flash and using a half-size file system
  - now: Mars rover Curiosity, six months after landing: one chip in the flash memory array gave errors during erase cycles, after about 50 erases of a rated 100,000; flight software errors made it worse, and the computer could not switch itself off; controllers swapped computers and later cut the bad flash out

## STO-020

Why: Quote matches. Laboratory test of two parts, so FAILURE FOUND becomes STUDY. The report was published in March 2009.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: 2008
  - now: 2009
- `report_id`
  - was: 2008 flash memory report
  - now: JPL Publication 09-9

## STO-021

Why: Quote matches. A lessons paper from 2002, updated in 2013, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## STO-022

Why: Quote matches. A review with laboratory tests, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## SW-005

Why: Read in a third-party copy. Probable cause is the crew landing on the wrong runway; the reset was a distraction, so CAUSE becomes FAILURE FOUND. Summary completed.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `event_summary`
  - was: Dual FMC reset during flight; the issue was with the system's software, known before the incident; a fix had been released about one month earlier; a procedural workaround existed
  - now: Boeing 737-9 at Pittsburgh: both flight management computers reset during the approach; the crew landed on the wrong parallel runway; the software issue was already known and a fix was about one month old; nobody hurt, no damage

## SW-007

Why: Read as the abstract on the NASA record page. The row named the wrong flight: the 2007 paper is about a Boeing 777-200 on 1 August 2005, not the 2008 A330 upset. Event, year, number and source corrected.

- `year`
  - was: 2008
  - now: 2005
- `report_id`
  - was: AO-2008-070
  - now: NTRS 20070034017
- `source`
  - was: ATSB (via NASA NTRS)
  - now: NASA NTRS (on the ATSB investigation)
- `failure_mode`
  - was: Anomaly in original software not detected in certification
  - now: Anomaly in original software -> readings from a known faulty accelerometer were used -> upset in flight
- `event_summary`
  - was: Qantas A330 in-flight upset (ATSB AO-2008-070): the ADIRU anomaly had existed in the original ADIRU software and had not been detected in the testing and certification process
  - now: Boeing 777-200, Australia to Malaysia, 1 August 2005: a significant upset on autopilot; the software let readings from an accelerometer already known to be faulty reach the flight computers; the anomaly had been there from the start and testing and certification had not found it

## SW-014

Why: Read in the agency file. Quote matches. Same recall as TRN-010. The row left out the damage: the software could wreck transistors first. Failure mode and summary corrected.

- `failure_mode`
  - was: ECU reset -> hybrid system shutdown
  - now: Software overheats inverter transistors -> transistors damaged -> fail-safe mode; rarely the ECU resets and the hybrid system shuts down
- `event_summary`
  - was: Toyota hybrid: in limited instances the motor/generator ECU could reset, causing the hybrid system to shut down and the vehicle to stop while being driven
  - now: Toyota hybrid: under high load the control software could damage transistors in the inverter; in most cases the car goes into fail-safe mode; in limited instances the motor/generator ECU could reset and the car stop while being driven

## SW-017

Why: Quote matches. SW-018 is another revision of the same report: count once. The error sat in the simulator. The report puts the root cause on engineering rigor, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `subtype`
  - was: Integrated control system (ICS) controller software
  - now: Plant simulator, model of the feedwater controller
- `failure_mode`
  - was: Unknown software error -> simulator did not match plant
  - now: Simulator did not match the plant -> control settings set wrong -> two scrams during testing

## SW-018

Why: Quote matches. SW-017 is another revision of the same report: count once. The error sat in the simulator. The report puts the root cause on engineering rigor, so CAUSE becomes FAILURE FOUND.

- `evidence`
  - was: CAUSE
  - now: FAILURE FOUND
- `subtype`
  - was: Integrated control system (ICS) controller software
  - now: Plant simulator, model of the feedwater controller
- `failure_mode`
  - was: Unknown software error -> scrams during testing
  - now: Simulator did not match the plant -> control settings set wrong -> two scrams during testing

## SW-019

Why: Quote sense matches. The number 79 is not in the document: it counts 143 software events in reports from 1994 to 1998. Subtype and summary corrected. A survey, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `source`
  - was: NRC NUREG/CR study
  - now: NRC paper
- `subtype`
  - was: Nuclear I&C software (LER review, 79 events)
  - now: Nuclear I&C software (review of 143 software events)
- `event_summary`
  - was: NRC review of 79 LERs on computer-based digital systems: software errors categorised; requirements errors plus incomplete software together over 53% of the software errors found in LERs
  - now: NRC paper on instrument and control failures in reports from 1994 to 1998: 143 software events sorted by kind; requirements errors and incomplete software together make over 53% of them

## SW-020

Why: Quote and counts match. The conference is PSAM 18, July 2026, not 2018. A survey, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: 2018
  - now: 2026
- `source`
  - was: NRC / INL (PSAM 2018)
  - now: NRC / INL (PSAM 18)

## SW-021

Why: Quote found in the board report on a NASA site. The old link is dead; link replaced.

- `url`
  - was: https://discovery.larc.nasa.gov/PDF_FILES/mco_report_2.pdf
  - now: https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf

## SW-022

Why: Read whole on the NASA lessons site. Quote matches. A general lesson dated June 2009, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY
- `year`
  - was: n.d.
  - now: 2009

## SW-023

Why: The site did not answer. A study by its own words, so FAILURE FOUND becomes STUDY.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## SW-024

Why: Read in the agency file. Quote matches. The file is the transcript of a public board meeting. Damage and injuries added.

- `failure_mode`
  - was: Programming error -> hydraulic shock -> ammonia release
  - now: Programming error -> hydraulic shock -> weld and pipe rupture -> ammonia release
- `event_summary`
  - was: Millard Refrigerated Services, 2010: an operator cleared an alarm, resetting the defrost cycle; a programming error in the control system let the evaporator go from defrost to refrigeration without bleeding hot gas; hydraulic shock; 32,100 lb ammonia released
  - now: Millard Refrigerated Services, 2010: after a power outage an operator cleared alarms and the defrost cycle reset; a programming error let the evaporator go from defrost to refrigeration without bleeding hot gas; the shock cracked a manifold weld and a pipe; 32,100 lb ammonia released; 153 people hurt

## SW-025

Why: Read in the agency file. Quote matches. The software did what it was set to do. Failure mode corrected. CONTEXT fits.

- `failure_mode`
  - was: Unanticipated control system data changes did not trigger alarms
  - now: Pump seal fails -> readings change but never reach an alarm limit -> nobody warned -> tank farm fire

## SW-026

Why: Read in the agency file. Quote matches. The software gave the alert and held the step; it was overridden by hand. Failure mode and summary corrected. CONTEXT fits.

- `failure_mode`
  - was: Control system alerted EO injection failure; leak
  - now: Control system alerted, cycle aborted; safeguard then overridden by password -> explosion
- `event_summary`
  - was: Sterigenics, 2004: the Antares control system alerted operators of an EO injection failure during a cycle in Chamber 7; ethylene oxide leaked from the chamber door
  - now: Sterigenics, 2004: the control system alerted operators of an EO injection failure in Chamber 7 and the cycle was aborted; during maintenance a password was used to skip the gas wash with about 50 lb of gas still inside; it reached an open flame and exploded; four workers hurt

## SW-027

Why: Read whole on the NASA lessons site. Quote matches. This row was STO-019 in the storage table. The flash memory was full, not faulty. The event was in January 2004.

- `year`
  - was: n.d.
  - now: 2004
- `subtype`
  - was: Flash memory (file system overburden)
  - now: Flight computer operating system settings (file and memory management)
- `failure_mode`
  - was: Flash memory overburdened -> reset loop
  - now: Two wrong settings -> files fill flash and system memory -> repeated resets

## ROB-003

Why: Read in the stored copy of the OSHA page. The robot did not strike anyone. Its arm was out of order, the worker took the parts out by hand, and the press closed. FAILURE FOUND becomes CONTEXT.

- `evidence`
  - was: FAILURE FOUND
  - now: CONTEXT
- `failure_mode`
  - was: struck-or-crushed
  - now: Robot arm out of order -> parts taken out by hand -> press closes
- `event_summary`
  - was: OSHA accident summary 159775.015 (2023-08-28), NAICS 326199, report 0453710: Employee Is Killed When Head Is Crushed Between Die
  - now: OSHA accident summary 159775.015 (2023-08-28), NAICS 326199, report 0453710: injection molding press; its robot arm was out of order, the worker took parts out by hand, and the die closed; the worker died

## ROB-004

Why: Read in the stored copy of the OSHA page. It is a robot cell, a palletizer. Summary completed.

- `event_summary`
  - was: OSHA accident summary 151758.015 (2022-11-29), NAICS 322211, report 0830400: Employee Is Killed While Lubricating Machine Rollers
  - now: OSHA accident summary 151758.015 (2022-11-29), NAICS 322211, report 0830400: worker lubricating conveyor rollers inside a live robotic palletizer cell; passing over the light sensor set the robot arm moving; the worker died

## ROB-006

Why: Read in the stored copy of the OSHA page. It is a robot, a gantry that moves parts between machines. Summary completed.

- `event_summary`
  - was: OSHA accident summary 140862.015 (2021-11-03), NAICS 336310, report 0524700: Employee Is Killed When Entangled In Machine
  - now: OSHA accident summary 140862.015 (2021-11-03), NAICS 336310, report 0524700: worker repairing a switched-off machine, upper body through its part door; the gantry robot that serves the line was still live and struck the worker, who died

## ROB-008

Why: Read in the stored copy of the OSHA page. A gantry robot rejected a board and the board struck the worker, not the robot. Summary completed.

- `event_summary`
  - was: OSHA accident summary 120779.015 (2019-10-16), NAICS 327390, report 0418100: Employee Is Struck By Rejected Fiber Concrete Board And Crus
  - now: OSHA accident summary 120779.015 (2019-10-16), NAICS 327390, report 0418100: worker entered an area chained off with lockout signs to free a jammed pallet; a gantry robot rejected a fiber concrete board, which crushed the worker against a stack of boards

## ROB-023

Why: Quote matches. Police say the taxi was turning from the correct lane and the pickup struck it. FAILURE FOUND becomes CLEARED.

- `evidence`
  - was: FAILURE FOUND
  - now: CLEARED

## ROB-025

Why: The entry is EAISI-062, not 056. The date is a news date. Quote sense matches.

- `report_id`
  - was: EAISI-056
  - now: EAISI-062

## ROB-029

Why: Matches. The date is on the page: 15 January 2026. It stood on the tracks about 15 minutes.

- `year`
  - was: n.d.
  - now: 2026

## ROB-032

Why: The page dates it 26 October 2026, not 16 November. It calls the robot a Starship robot; one of its five reports says Bolt. Name left open.

- `subtype`
  - was: Delivery robot (Bolt)
  - now: Delivery robot (Starship by the page, Bolt in one linked report)
- `event_summary`
  - was: Bolt delivery robot entered a pedestrian crossing on a red light in Tallinn (2026-11-16); a bus braked sharply and up to nine passengers were injured
  - now: Delivery robot entered a pedestrian crossing on a red light in Tallinn (2026-10-26); a bus braked sharply and hit it; up to nine passengers were injured

## ROB-034

Why: Counts match. A study of 8,061 reports, not one event, so FAILURE FOUND becomes STUDY. The page notes no evidence that the robots used AI.

- `evidence`
  - was: FAILURE FOUND
  - now: STUDY

## ROB-035

Why: Read in the agency table, whole narrative. It is the company's own report, not verified by the agency. FAILURE FOUND becomes CLEARED.

- `evidence`
  - was: FAILURE FOUND
  - now: CLEARED

## ROB-036

Why: Read in the agency table, whole narrative. It is the company's own report, not verified by the agency. FAILURE FOUND becomes CLEARED.

- `evidence`
  - was: FAILURE FOUND
  - now: CLEARED

## ROB-037

Why: The page gives two dates, 12 August and 2 July 2015. The name of the person who died is replaced by [worker].

- `report_phrase`
  - was: the received quote, which holds the name of the person who died
  - now: A factory robot at the SKH Metals Factory in Manesar, India pierced and killed 24-year-old worker [worker] when [worker] reached behind the machine to dislodge a piece of metal stuck in the machine.

## SEC-001

Why: Quote completed: the source goes on to say that questions remain.

- `report_phrase`
  - was: Stuxnet is a reasonable explanation for the apparent damage to module A26.
  - now: Although Stuxnet is a reasonable explanation for the apparent damage to module A26, questions remain about this conclusion.

## SEC-005

Why: Read in the agency file. Quote matches. The maker says it has not determined that this is a defect. No failure is recorded, so FAILURE FOUND becomes DEFECT ONLY.

- `evidence`
  - was: FAILURE FOUND
  - now: DEFECT ONLY

## FBL-001

Why: Quote matches. The lag is in the source: the nozzles followed the tail by about 0.1 second. Report number was empty.

- `evidence`
  - was: TO CHECK
  - now: CAUSE
- `report_id`
  - was: (empty)
  - now: VOID
- `event_summary`
  - was: YF-22: pitch oscillation between pilot and flight control on a low pass
  - now: YF-22, Edwards Air Force Base, 25 April 1992: pitch oscillation between pilot and flight control at about 40 feet during a second go-around

## FBL-002

Why: Limits and delay match. The page gives no year, so 1993 becomes n.d.; it names the Stockholm Water Festival. A quote was added.

- `evidence`
  - was: TO CHECK
  - now: CAUSE
- `report_id`
  - was: (empty)
  - now: VOID
- `year`
  - was: 1993
  - now: n.d.
- `report_phrase`
  - was: VOID
  - now: The roll input was sufficient to drive the actuation to the deflection limit and shortly after the rate limit was reached.

## FBL-003

Why: Quote and crowd figures match. Report number was empty.

- `evidence`
  - was: TO CHECK
  - now: CAUSE
- `report_id`
  - was: (empty)
  - now: VOID

## FBL-004

Why: Quote and numbers match. The report describes no failed equipment and leaves about 100 MW of other trips open.

- `evidence`
  - was: TO CHECK
  - now: CAUSE

## FBL-005

Why: Quote and threshold match. The record linked is one of the products, 85 units; its text covers both pumps. A recall, no event described.

- `evidence`
  - was: TO CHECK
  - now: CAUSE

## FBL-006

Why: Numbers and date match. A press article. The quote was VOID and is now filled. Why one implant stopped in 2013 is not given.

- `evidence`
  - was: TO CHECK
  - now: FAILURE FOUND
- `report_id`
  - was: (empty)
  - now: VOID
- `report_phrase`
  - was: VOID
  - now: No repairs or replacements are possible, however, for the implants themselves.

## FBL-001

Why: Quote matches. The lag is in the source: the nozzles followed the tail by about 0.1 second. Report number was empty.

- `delay`
  - was: rate limiting added lag
  - now: nozzles lagged the tail by about 0.1 s; rate limits added more

## FBL-004

Why: Quote and numbers match. The report describes no failed equipment and leaves about 100 MW of other trips open.

- `delay`
  - was: VOID
  - now: trip in 10 milliseconds

## FBL-005

Why: Quote and threshold match. The record linked is one of the products, 85 units; its text covers both pumps. A recall, no event described.

- `any_part_failed`
  - was: software
  - now: YES (software)

## Moved out

- CON-032: It matched on the word connector. The H4 connector is a mechanical coupling on an offshore blowout preventer, and its bolts cracked. No electrical connector is involved. The facts in the row match the report. Moved on the owner's word, 2026-12-24.
- IC-016: Software fault, no damaged part named. The report was read and names no damaged part. Moved on the owner's word, 2026-12-24; now SW-009 in the software table.
- IC-017: Software fault, no damaged part named. The report was read and names no damaged part. Moved on the owner's word, 2026-12-24; now SW-012 in the software table.
- IC-020: Software fault, no damaged part named. The report was read and names no damaged part. Moved on the owner's word, 2026-12-24; now SW-010 in the software table.
- IC-021: Software fault, no damaged part named. The report was read and names no damaged part. Moved on the owner's word, 2026-12-24; now SW-011 in the software table.
- ELM-026: Mechanical part only: the grease seal and bearing of a helicopter drive clutch. The report names no motor, generator or electrical part. The facts in the row match the report. Moved on the owner's word, 2026-12-24.
- STO-019: No damaged part. The report, read whole, traces the resets to two wrong settings in the operating system; the flash memory was full, not faulty. Moved on the owner's word, 2026-12-24; now SW-027 in the software table.
- STO-026: No damaged part. The bulletin, read whole, says the drive may have been formatted wrongly at the factory; formatting it again is the repair. Moved on the owner's word, 2026-12-24; now SW-028 in the software table.
