# Documented capacitor failures — pilot for the documented-failure corpus

This is the corrected copy. The file as received is an earlier commit in the history of this path.
The table and note were found and written by another model; the checks and corrections are by Claude, 2026-12-24.
A row count given in the lines below is the count as received.

Status: PILOT (one family: capacitors). Written 2026-12-25 (UTC).
Files: `documented_failures_capacitors.csv` (48 rows) and this note.
Suggested placement in the repo: `matrices/documented_failures_capacitors.csv`
and `matrices/documentation/documented_failures_capacitors.md`.

## What this is

One row per incident in which a public investigation report or regulator filing
names a capacitor as the failed component, the cause, or the hazard.
Sources: NTSB, NRC (LER / Part 21 / RO), NHTSA (Part 573), OSHA accident search,
NASA NTRS, BSEE, MAIB, ATSB, TSB Canada, AAIB, AAIU Ireland, CENIPA, RAIB,
TTSB, CASA, NT WorkSafe. All rows were found by web search in Dec 2026; the
report phrase is quoted from the report text as returned by the search or
fetched document. Not every report was read end to end (see Gaps).

## Columns

| column | meaning |
|---|---|
| case_id | CAP-001 ... (stable within this file) |
| subtype | the capacitor kind as the report names it; "type not stated" when the report does not say |
| failure_mode | short phrase, taken from the report's own wording where possible |
| event_summary | one line: what happened |
| source | database or investigation body |
| report_id | report / recall / LER / accident number |
| year | incident year (not report year) |
| country | ISO-ish country name |
| evidence | CAUSE / FAILED HERE / FAILURE FOUND / CONTEXT / HAZARD and others (below; all labels are in the index) |
| report_phrase | a short verbatim phrase from the report |
| url | where the report was found |

## Evidence labels

- **CAUSE** — the report's probable cause or finding is on the capacitor: something is shown to have pushed it, and it something else.
- **POSSIBLE CAUSE** — as CAUSE, but the report gives what pushed it only as "can", "could" or "may". No capacitor row has it.
- **FAILURE FOUND** — the report records a capacitor failure, and nothing is shown to follow from it.
- **CONTEXT** — a capacitor was examined and reported, but the event is not attributed to it.
- **HAZARD** — the capacitor was present as a stored-energy hazard (electrocution, arc flash); no component failure claimed.
- **FAILED HERE** (the owner's rule, 2026-12-24) — the arrows leave the part and nothing is shown to have pushed it, or nobody has read the report yet. In a robotics row the part is the motion that hurt someone; the label does not say the robot was faulty.
- **CLEARED** — the report was read and the part or robot named in the row did not fail.
- **DEFECT ONLY** (added by Claude, PROPOSED) — a part was faulty, or could be, or misbehaved, and the report records no failure of it.
- **STUDY** (added by Claude, PROPOSED) — a survey, a set of laboratory tests or a general lesson, not one event.

CAUSE, POSSIBLE CAUSE, FAILED HERE and FAILURE FOUND are worked out from the arrows in `matrices/documented_failures_arrows.csv`. The other labels say what kind of record it is and are set by hand.

## Counts (computed from the 49 CSV rows by tools/check_documented_failures.py)

By evidence: FAILED HERE 20 · CAUSE 9 · HAZARD 8 · FAILURE FOUND 7 · CONTEXT 2 · DEFECT ONLY 2 · CLEARED 1.

By conditions: named 20 · VOID 12 · NOT TIED 10 · NOT READ 7.

By source: OSHA 8 · NTSB 7 · NRC LER 6 · BSEE 4 · NASA NTRS 4 · NHTSA 4 · AAIB 2 · NRC Part 21 2 · RAIB 2 · AAIC Thailand 1 · AAIU Ireland 1 · ATSB 1 · CASA (Australia) 1 · CENIPA 1 · MAIB 1 · NRC RO 1 · NT WorkSafe 1 · TSB Canada 1 · TTSB 1.

By group: type not stated 24 · power capacitor bank 6 · ceramic 3 · magneto 3 · motor capacitor 3 · tantalum 3 · aluminum electrolytic 2 · electrolytic, not further stated 2 · film 2 · not this part 1.

By check: CORRECTED 21 · CONFIRMED 16 · NOT REACHED 7 · PARTLY 4 · COPY ONLY 1.

## Failure modes seen (DERIVED)

- short circuit / dielectric breakdown → heat, smoke, fire (NTSB WPR20FA051, ATL04IA085;
  ATSB AO-2013-120; MAIB 28/2011; AAIC 74/2022; NRC LER 83-052, 84-010, 84-024, 81-027; BSEE)
- ESR rise and dry-out → open circuit / miscalibration (NRC Part 21 1999-091; NHTSA 19V-535, 19V-533, 19E-043)
- overheating without a stated mechanism (AAIB G-EZWX, G-EZWM; TSB A07F0101; CENIPA IG-191/2018)
- rupture / explosion with gas or vapour (MAIB 28/2011; RAIB 05/2018, 01/2020; BSEE Perdido)
- mechanical: ceramic cracking / delamination (NASA 20190002764), insulation tears (NTSB WPR23LA177),
  mounting-orientation restriction, before any failure (NRC Part 21 2001-020)
- stored-charge hazard: electrocution and arc flash (8 OSHA rows)

## Gaps — what was looked for and not found (honest limits)

- **CSB**: searched csb.gov for capacitor investigations. Nothing found where a
  capacitor is the cause; hits were static electricity (Barton Solvents), dust,
  the Deepwater Horizon BOP mux (connectors, not capacitors) and the ExxonMobil
  Torrance ESP. No CSB row in the CSV.
- **Supercapacitors**: no confirmed cell failure in a public database found.
  Two candidates were cleared: Kaohsiung LRT T05 (probable cause was LCL filter
  insulation, not the supercapacitor cells) and the 2015 Shanghai supercapacitor
  bus fire (investigation found the supercapacitor system undamaged; fan wiring).
  Only the TTSB row is in the CSV, marked CLEARED: the page read describes a NiMH battery
  string and names no capacitor.
- **FAA Service Difficulty Reports**: not queried.
- **Languages**: searches were in English; non-English databases (China, Japan,
  Korea) were reached only where search returned them.
- **Depth**: the report_phrase is from the returned text; most reports were not
  read in full. Treat "type not stated" (23 rows) as a real gap, not a guess.
- **No row** was found where a *repurposed* capacitor (the corpus's own topic)
  was the cause of an incident.

## PROPOSED — failure modes inferred from the reports (no single named case)

These are inferences, not rows; mark them PROPOSED per the corpus convention:

1. Ceramic MLCC flex crack from board flex or hand soldering → leakage → hot spot (basis: NASA 20190002764, NTSB WPR20FA051).
2. Tantalum surge-current / field-crystallisation failure when derating or surge test is inadequate (basis: NASA NEPP notes, not in CSV).
3. Withdrawn as an inference, there is a named case: CAP-023 states the chain itself, electrolyte loss → ESR rise → heating → more loss. The vent is not in it.
4. Film capacitor self-healing failure under repeated switching transients (basis: MAIB 28/2011).
5. Electrolytic capacitor short circuit after horizontal mounting (basis: NRC 2001-020).
6. Capacitor failure → gas/vapour release → explosion in a sealed enclosure (basis: RAIB 05/2018, 01/2020).
7. Magneto capacitor insulation breakdown → loss of spark (basis: NTSB WPR21LA098, LAX98LA308, WPR23LA177).
8. Supercapacitor capacitance fade / ESR rise / swelling (from the repo's own component spec; no public incident found).

## How to extend to the next family

1. Pick the family, list its subtypes from `components/<family>/`.
2. Query each database with the subtype name + "failure"/"incident" (NTSB CAROL,
   NRC ADAMS, NHTSA recalls, OSHA accident search, NASA NTRS, BSEE, MAIB, ATSB,
   TSB, AAIB, RAIB, TTSB, CASA, CENIPA).
3. One row per incident; keep the evidence label; quote the report phrase; keep the URL.
4. Recount with a script — do not type the totals by hand.

## Checked against the reports (Claude, 2026-12-24)

Each row's result is in `matrices/documented_failures_checks.csv`, the autopsy fields are in
`matrices/documented_failures_autopsy.csv`, and every changed cell is in
`documented_failures_changes.md`.

- Not reached: CAP-011, CAP-014, CAP-016, CAP-040, CAP-042, CAP-045, CAP-047.
- Read only in part, or only as a copy or abstract: CAP-006, CAP-008, CAP-024, CAP-036, CAP-039.
