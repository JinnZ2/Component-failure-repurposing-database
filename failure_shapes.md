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
6. put the whole load on what is left: does it carry it, for how long, and does the
   load still sit the same way?
7. a part with no backup never shows up in step 2. List it: what wears in it, and who
   can see it
```

Steps 1 to 5 find what the parts share. Step 6 finds the opposite: two parts that meet
their load only together, where losing one is what takes the other.

Shapes with no row yet, OWED: a standby that died unseen while it sat idle; a gauge that
reads wrong and gets the sound unit shut down; one bad batch behind every spare.

Fill every slot. Write VOID in a slot with nothing in it. The Status tag covers what
happened. Relation, what hides it and check are DERIVED readings of the case.

## Four questions for the reader

A shape can hide a miss as well as show one. These four come from what physics missed
in 1400, 1600, 1800 and around 2000. They were picked with hindsight, so they are
PROPOSED.

| Ask | The old miss | Asked of this table |
|---|---|---|
| What is everywhere here, so nobody writes it down? | Motion seemed to need a keeper, because drag was everywhere | Only the satellite row says how many similar systems never failed; the rest are OWED. The operator says [every craft of the model launched before August 1997](https://spacenews.com/?p=30054) carries the tin plated relays. By [one launch table](https://space.skyrocket.de/doc_sat/hs-601.htm) that is 34 launched, 30 in orbit, and NASA lists 8 of them with controller failures. That is a count, not a rate: the years each craft was watched aren't in it. 8 is a floor: NASA's page says its list is not complete, none of the six Navy craft in the 30 is on that public list, and whether none failed or none was reported is VOID. In one operator's fleet the count is closed: 6 carried the relays, 4 lost both controllers, 2 had [both still working at the end of 2009](https://www.sec.gov/Archives/edgar/data/1037388/000119312510051613/d10k.htm) |
| Is this zero real, or is the tool too coarse? | No shift was seen in the stars, so the Earth was held still | A list of accidents shows total losses. Partial ones need a count of their own, as the diesel row's source made: 74 partial of 138 |
| Does it work for the reason given? | Heat as a fluid gave right answers about engines | "Keep backups apart" holds, though most shared-cause events stop short of all units |
| What small misfit is being blamed on the instrument? | Two thirds of the expected solar neutrinos were missing, and the Sun models were blamed first | The gap between the first and second failure |

The last one gives a use: when one unit of a pair goes, plan for its twin. The measured
gaps run from 16 to about 135 months, so the date is unknown, and watching gives no sure
warning.

Two sources disagree on one craft, and the count is left open there: the maker called
Galaxy IV's second failure [a random event](https://www.energy-daily.com/reports/HS_601_Satellite_Launches_Ready_To_Resume.html),
unlike the relay shorts, while the list NASA hosts marks its first failure as not whiskers.

Sources: [star sizes and the telescope](https://arxiv.org/pdf/2112.11343),
[impetus](https://en.wikipedia.org/wiki/Theory_of_impetus),
[early thermodynamics](https://physicstoday.aip.org/features/a-sketch-for-a-history-of-early-thermodynamics),
[solar neutrinos](https://en.wikipedia.org/wiki/Solar_neutrino_problem).

## Boundary

In scope: materials, physical parts, and dependencies between them.

Software, packages and code stay out of this table. Writing down how a running system
fails can also show someone how to break it. The same steps work there, but the
results go to the owner of that system privately and are not posted here.

`python3 -I tools/check_failure_shapes.py` stops on an empty table, a row outside the two
layers, an empty slot, a missing source, an observed row that doesn't say what happened, a status
that isn't one of the four tags, or text
that looks like an address, a software version or a vulnerability number. Words that often
belong to software get a LOOK line, which doesn't stop anything. It can't tell what a row is
about: before posting, a person names the thing in it that can be touched.

## First use, on this repository

Note 2026-12-24: the fallback row of the table is about `emergency_communication/`. The
channels differ in signal, and no file there says what powers them or whether they share
a board. Two name the same pin. The channel files are left as they are; the row records the gap.
