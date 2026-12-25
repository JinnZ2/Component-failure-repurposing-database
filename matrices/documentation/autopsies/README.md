# Autopsy form for a documented failure

Status: PROPOSED. Form and pages by Claude, 2026-12-24, on the owner's idea.

A table row says a part failed. An autopsy asks what the report shows: what went first, what it hurt, and why nobody saw it.
Fill a field only from the report. Not in the report means VOID. Never fill one from the table's own summary.

| field | holds |
|---|---|
| body | agency, plant or site, and report number. A report number alone is not a body: two plants can use the same one |
| part_state | one of the states below |
| failed_first | the part or condition where the report's chain starts |
| damaged_by | what reached this part, if it was not first |
| dead_since | when it failed, if that was before the event |
| what_hid_it | why nobody saw it before the event |
| found_by | test, teardown, telemetry or maker's statement |
| left_open | what the report says it could not determine |

## Part states

- **FAILED FIRST**: the chain starts at this part.
- **HURT BY SOMETHING ELSE**: another part, a hand, water, heat or a bad installation reached it.
- **HEALTHY, FED A BAD INPUT**: the part did what it was told. The damage, if any, starts in the instruction or the supply.
- **HEALTHY, WRONG PLACE**: it worked, but what it watches for never reached it.
- **WRONG PART**: it was not the part the job needed.
- **NOT THE PART**: something next to it failed.
- **NOT THERE**: the space had no such part.
- **NO FAILURE**: a hazard, or a defect found before anything failed.
- **UNDETERMINED**: the report was read and does not say.
- **VOID**: the report was not read far enough to say.

## Changed from the first draft of the form

- "Hurt by another part" became "hurt by something else", because water, heat and hands did much of it.
- Added: HEALTHY, WRONG PLACE; NOT THERE; NO FAILURE; UNDETERMINED; VOID.
- `body` now needs the plant or site, not only the number.

Every row's fields are in `matrices/documented_failures_autopsy.csv`. What led to what is in
`matrices/documented_failures_arrows.csv`; the old `chain` field went there, one arrow for each step. Most of the longer fields there are still VOID: they were filled only where the report was read for them.

## First four

1. [WPR20FA051](autopsy_WPR20FA051.md): a small jet burns on the ground
2. [Oconee 2, 1992](autopsy_oconee2_1992.md): diodes trip a power station and are healthy
3. [MIA99IA046](autopsy_MIA99IA046.md): both generators drop out on approach
4. [MIA98IA100](autopsy_MIA98IA100.md): one loose wire takes both generators
