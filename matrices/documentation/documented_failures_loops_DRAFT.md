# Feedback loop failures, family 15: DRAFT

Status: DRAFT and PROPOSED. Six starter rows, drafted and checked by Claude, 2026-12-24. GPT read five of the six (not FBL-005), before the arrows, and found that FBL-004 does not close.
The draft as first written is an earlier commit in the history of this table's path.

The unit here is the loop, not a part: sense, compare, act, the world, and back to sense, with a delay on the way.
Every part can work and the loop can still fail. That is what the other tables have no place for.

Extra columns: `sense`, `compare`, `act`, `delay`, `also_in_loop` (a person, a crowd, a second machine) and `any_part_failed`.

The labels come from the arrows, as in every table. A row is a loop when its own arrows leave the part and come back to it.
Rings the arrows close: CAP-023, FBL-001, FBL-003. The checker works that out again each time.
CAP-023 sits in the capacitor table: a part that dries, heats and dries faster. The other four rows here are here because the source, or the first draft, called them loops. Their arrows do not come back yet.

## Counts (computed from the 6 CSV rows by tools/check_documented_failures.py)

By evidence: CAUSE 5 · FAILURE FOUND 1.

By conditions: named 6.

By source: National Academies, Aviation Safety and Pilot Control, ch. 2 2 · FDA recall, class I 1 · IEEE Spectrum 1 · Ingenia 1 · NERC disturbance report 1.

By group: machine and body 2 · machine and pilot 2 · power grid 1 · structure and people 1.

By check: CORRECTED 6.

## What the rows show (DERIVED)

- No part broke: a pilot and a flight control system drove each other (FBL-001); walkers and a bridge did (FBL-003)
- FBL-004 is one source fanning out, not a ring. Line faults distorted the wave and each solar inverter read it for itself.
  Read again for this: no sentence says one trip caused another
- FBL-002 runs in a line as the source tells it: large input, controls at their limits, late answer, control lost
- FBL-005: the way back, from insulin through the body to the sensor, is not in the recall text
- FBL-006 is a loss of support: an eye implant lost its maker
- Delay is named in three of six rows, and in FBL-002 the reach of the controls set it: under 100 to about 800 milliseconds

## Loops that already have a home

Counted in their own tables, linked here only: TRN-004 (track circuit lost a stopped train), SEN-005 and SW-008 (a wrong
angle reading, obeyed), RES-021 (feedback path opened), RES-004 (feedback open in a voltage regulator), TRN-001 (engine governor lost its supply).

## Gaps

- Not searched yet: pacemakers, nerve and hearing implants, powered limbs, ventilators, building heat and air, living loops.
- FBL-006 rests on a press article. FBL-005 is a recall text and describes no event.
- Six rows are well known cases. That favours big events.
