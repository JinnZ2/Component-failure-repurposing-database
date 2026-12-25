# Documented failures — index of the 13 family files

Written 2026-12-25 (UTC). Same schema in every file:
case_id, subtype, failure_mode, event_summary, source, report_id, year, country, evidence, report_phrase, url

Evidence labels: CAUSE (report names the part as cause) · FAILURE FOUND (failure recorded, not the probable cause) · CONTEXT (examined, not attributed) · HAZARD (stored-energy / exposure hazard).

| family | rows | CAUSE | FAILURE FOUND | CONTEXT | HAZARD | top sources |
|---|---|---|---|---|---|---|
| capacitors | 48 | 26 | 12 | 2 | 8 | OSHA 8, NTSB 7, NRC LER 6 |
| connectors | 32 | 24 | 8 | 0 | 0 | NHTSA 7, NTSB 6, NASA LLIS 6 |
| diodes | 28 | 25 | 2 | 1 | 0 | NRC LER 8, NTSB 7, NHTSA 2 |
| electromechanical | 32 | 31 | 1 | 0 | 0 | NTSB 12, NRC LER 8, NHTSA 6 |
| inductors | 16 | 13 | 2 | 1 | 0 | NTSB 6, NHTSA 3, NRC LER 2 |
| integrated_circuits | 21 | 15 | 6 | 0 | 0 | NRC LER 7, NHTSA 6, NASA NTRS 2 |
| power_components | 57 | 42 | 2 | 3 | 10 | NRC LER 18, NTSB 12, OSHA 10 |
| resistors | 29 | 21 | 5 | 2 | 1 | NRC LER 8, NTSB 7, NASA NTRS 2 |
| sensors | 37 | 26 | 9 | 2 | 0 | NRC LER 11, NTSB 8, NHTSA 6 |
| robotics | 36 | 0 | 27 | 0 | 0 | OSHA accident search 19, AIID 8, Robo Incidents 5 |
| software | 26 | 20 | 4 | 2 | 0 | NHTSA 6, NTSB 5, NRC LER 4 |
| storage | 27 | 15 | 7 | 5 | 0 | NRC LER 10, NTSB 3, NASA NEPP 3 |
| transistors | 23 | 15 | 8 | 0 | 0 | NHTSA 5, NRC LER 4, NTSB 3 |
| **total** | **412** | | | | | |

Cross-file note: robotics is a new family (no components/ spec; subtype = robot class, not component;
9 of its rows carry the ALLEGED label). software is a new family (no components/ spec); five NHTSA software rows are duplicated
between integrated_circuits and software (IC-016, IC-017, IC-019, IC-020, IC-021 = SW-009..013).
power-diode rows sit in the power-components file (PWR-024..038);
power-transformer rows sit there too and overlap the inductor family's transformer spec;
photodiode rows sit in the diodes file; RTD rows sit in the sensors file.

Known gaps repeated in each family note: no CSB rows except one CONTEXT (Arkema),
no OSHA rows except capacitors and power components, no systematic FAA SDR query, no repurposed-part incident.
