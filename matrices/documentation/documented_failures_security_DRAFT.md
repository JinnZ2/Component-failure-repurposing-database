# Security failures, family 14: DRAFT

Status: DRAFT and PROPOSED. Seven starter rows, drafted and checked by Claude, 2026-12-24. No other model has looked at them.
The draft as first written is an earlier commit in the history of this table's path.

In a software failure the part did what it was told. In a security failure it did what it was told by someone else.
Either way the part can look dead and be healthy, or be wrecked by orders it followed. That is why this family sits in a repurposing repo.

Scope: what failed, how it was seen, what it reached. No attack steps and no exploit detail.

`damage_reached` is an extra column, shared with the software table.

## Counts (computed from the 7 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 3 · FAILURE FOUND 2 · CONTEXT 1 · DEFECT ONLY 1.

By conditions: named 5 · NOT TIED 2.

By source: MITRE ATT&CK 2 · BSI, via PBS NOVA 1 · DHS NCCIC 1 · Institute for Science and International Security 1 · NHTSA Part 573 1 · Viasat 1.

By group: plant or process controller 4 · network device 2 · vehicle 1.

By check: COPY ONLY 3 · CONFIRMED 2 · CORRECTED 2.

## What the rows show (DERIVED)

- A part damaged: a furnace (SEC-002); centrifuges, inferred by the source and not inspected (SEC-001)
- A device knocked out: substation converters (SEC-003); satellite modems, which a factory reset restores (SEC-006)
- A spill with no part named as broken: about 800,000 liters of sewage (SEC-004)
- An opening found, no damage reported: a vehicle radio (SEC-005); a safety controller (SEC-007)
- In two of the seven the warnings were silenced first (SEC-001, SEC-004)

## Gaps

- The German agency report behind SEC-002 was not opened. SEC-003 and SEC-004 rest on a knowledge base, not on the investigation reports.
- Seven rows are a start, not a survey. How they were picked: well known cases with a public page. That favours big events.
