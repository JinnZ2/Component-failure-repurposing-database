# Failure shapes: materials and dependencies

PROPOSED, co-authored, CC0. Table: `matrices/failure_shapes.csv`.

A failure has a shape that can move from one system to another. The part changes. The relation stays.

```
happened -> relation -> what hides it -> check
```

## Reading a system with it

```
1. list the parts and what each one needs        (material, supply, place, driver)
2. mark every need that two parts share
3. take one shared need away
4. count what still works
5. compare that count with the number of backups on paper
```

Fill every slot. Write VOID in a slot with nothing in it. The Status tag covers what
happened. Relation, what hides it and check are DERIVED readings of the case.

## Four questions for the reader

A shape can hide a miss as well as show one. These four come from what physics missed
in 1400, 1600, 1800 and around 2000. They were picked with hindsight, so they are
PROPOSED.

| Ask | The old miss | Asked of this table |
|---|---|---|
| What is everywhere here, so nobody writes it down? | Motion seemed to need a keeper, because drag was everywhere | No row says how many similar systems never failed. OWED. A first step for the satellites: [35 of the model were in orbit in 1998](https://www.spacedaily.com/reports/HS_601_Satellite_Launches_Ready_To_Resume.html), and NASA lists 8 with controller failures. How many carried the tin plated relays: VOID |
| Is this zero real, or is the tool too coarse? | No shift was seen in the stars, so the Earth was held still | Accident reports show total losses. Partial ones go uncounted |
| Does it work for the reason given? | Heat as a fluid gave right answers about engines | "Keep backups apart" holds, though most shared-cause events stop short of all units |
| What small misfit is being blamed on the instrument? | Two thirds of the expected solar neutrinos were missing, and the Sun models were blamed first | The gap between the first and second failure |

The last one gives a use: when one unit of a pair goes, start watching its twin.

Sources: [star sizes and the telescope](https://arxiv.org/pdf/2112.11343),
[impetus](https://en.wikipedia.org/wiki/Theory_of_impetus),
[early thermodynamics](https://physicstoday.aip.org/features/a-sketch-for-a-history-of-early-thermodynamics),
[solar neutrinos](https://en.wikipedia.org/wiki/Solar_neutrino_problem).

## Boundary

In scope: materials, physical parts, and dependencies between them.

Software, packages and code stay out of this table. Writing down how a running system
fails can also show someone how to break it. The same five steps work there, but the
results go to the owner of that system privately and are not posted here.

`python3 -I tools/check_failure_shapes.py` stops on a row outside the two layers, an
empty slot, a missing source, or text that looks like an address, a version or a
vulnerability number. It is a pattern check, and a software failure described in plain
words passes it. A person or a second reader still looks before posting.

## First use, on this repository

Note 2026-12-24: the last row of the table is about `emergency_communication/`. The
channels differ in signal, and no file there says what powers them. Two default to the
same pin. The channel files are left as they are; the row records the gap.
