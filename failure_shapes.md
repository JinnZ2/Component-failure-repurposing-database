# Failure shapes: materials and dependencies

PROPOSED, co-authored, CC0. Table: `matrices/failure_shapes.csv`.

A failure has a shape that can move from one system to another. The part changes. The relation stays.

```
happened -> relation -> what hides it -> check
```

## Reading a system with it

```
1. list the parts and what each one needs        (material, supply, place, driver, and
   the procedure, the hands and the belief behind it)
2. mark every need that two parts share
3. take one shared need away. Then take away everything one event there would take at once
4. count what still works
5. compare that count with the number of backups on paper
6. put the whole load on what is left: does it carry it, for how long, and does the
   load still sit the same way?
7. a part with no backup never shows up in step 2. List it: what wears in it, and who
   can see it
8. for every check you lean on: would it show this failure, in the time and at the load it
   runs? What grows between checks?
```

Steps 1 to 5 find what the parts share. Step 6 finds the opposite: two parts that meet
their load only together, where losing one is what takes the other. Step 8 asks about the
looking itself: on Eastern 855 the engines were motored about 10 seconds, and a leak needed
about 20 to show.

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
| Is this zero real, or is the tool too coarse? | No shift was seen in the stars, so the Earth was held still | A list of accidents shows total losses. Partial ones need a count of their own, as the diesel row's source made: of 138, 22 took every unit, 42 almost did and 74 took part of them |
| Does it work for the reason given? | Heat as a fluid gave right answers about engines | "Keep backups apart" holds, though most shared-cause events stop short of all units |
| What small misfit is being blamed on the instrument? | Two thirds of the expected solar neutrinos were missing, and the Sun models were blamed first | The gap between the first and second failure. And the operator says the risk [appears to decline as these satellites age](https://www.sec.gov/Archives/edgar/data/1037388/000119312510051613/d10k.htm), where a growing whisker would suggest it rises. Weak ones that went first would fit that too. Not settled |

The last one gives a use: when one unit of a pair goes, plan for its twin. The measured
gaps run from 16 to about 135 months, or 136 to 139 by the date on NASA's list, so the date is unknown, and watching gives no sure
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
layers, an empty slot, two rows that are the same, a source that says it is missing, an observed row that doesn't say what happened, a status
that isn't one of the four tags, or text
that looks like an address, a software version or a vulnerability number. Words that often
belong to software get a LOOK line, which doesn't stop anything. So do a source with no address,
and a number like 1.2.3 after a word like "fig" or "procedure", or a date with the year first:
the checker lets those through and can't tell them from a software version. It can't tell what a row is
about: before posting, a person names the thing in it that can be touched.

## First use, on this repository

Note 2026-12-24: the fallback row of the table is about `emergency_communication/`. The
channels differ in signal, and no file there says what powers them or whether they share
a board. Two name the same pin. The channel files are left as they are; the row records the gap.

## Notes for review

State on 2026-12-30: Kimi read [the version of 2026-12-27](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/returns/WO-FAILSHAPE3/Kimi.md), `df77d0b`, without seeing any other
answer, by its own statement. It passed rows on United 232, Fukushima, the fallback channels and the Silver Bridge,
passed Eastern 855 with one cause left out, failed the tin row, and gave no verdict on the page.
The diesel report and the scurvy report didn't open for it, so those two rows are UNASSESSED.
No family outside Claude has read the changes made after that, listed below. Before Kimi, GPT (fail) and
Gemini (hold) each read the first version, `98c1f6e`, without seeing the other's answer.
Grok read part of the second, `336b667`, and passed it. That is
[not a pass on the page](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/returns/WO-FAILSHAPE2/CLAUDE_CHECK.md):
it covers what happened in two rows and the checker, Lime for lemon is UNASSESSED, and five
rows are NOT DONE. Claude wrote all versions and checked each point at the sources.

Changed since GPT and Gemini looked:

```
page      steps 6 and 7; the OWED shapes; satellites as a count, not a rate
table     Eastern 855: two mechanics, not one hand. The first version was wrong
          lime for lemon: two conditions instead of one
          Silver Bridge: new row
          Eastern 855 and Silver Bridge, after Grok's look: the causes the NTSB names,
          which Claude's rows had left out
          fallback channels: supply not written, instead of one board
checker   stops a made-up status, an empty table, a missing source;
          lets loads and drawing numbers through; asks for a second look at software words
tests     new: tools/test_check_failure_shapes.py
```

Changed after Kimi looked, each point checked at its source first:

```
table     tin: every craft counted is named, both dates for PAS-4's first loss are given, and
          the row says why Galaxy IV is set aside. Kimi counted four craft with one lost, the
          row said three. Both are right: the fourth is PAS-4, which NASA's list still shows
          working and whose operator reports it lost in 2010
          Eastern 855: the contributing cause the NTSB names, the FAA's inspectors
          fallback channels: the source is a link now
page      step 1 asks for procedure, hands and belief; step 3 for everything one event takes;
          step 8 is new, and asks whether the check could have shown it. Eastern 855 was in
          the table and the steps could not have found it
          the diesel count: 22, 42 and 74 of 138
          the operator's line that the risk falls with age, which the row doesn't explain
checker   stops a source that says it is missing in other words, and the same row twice;
          lets procedure numbers and dates with the year first through, with a LOOK
```

Most worth checking, first one first:

| Row | What to check | What was read | Still open |
|---|---|---|---|
| Lime for lemon | Do both conditions stand: no juice in the sledge rations, and a weaker substitute on the ships? | The 1877 report as excerpts from the first part of its [scan text](https://archive.org/details/b24397945), Hansard and two later papers as excerpts. The 1877 BMJ pages were not opened | How much each condition did is VOID. On the ships it was one man on each, 2 of 60 cases. The 1918 strength tests used other juice, so what the 1875 juice held is VOID |
| Two bars, one pin | Is the NTSB's cause given right, and does the relation hold beside it: two parts that carry the load only together? | One NTSB page | Grok matched what happened. Kimi matched the cause and holds that the relation stands |
| One missing seal, three engines | Are the NTSB's three causes given right, with the belief that the seals came fitted only as something that may have influenced the mechanics? | The NTSB report, 11 pages of the scan, and its conclusions | Kimi read the whole report and matched the three causes and the belief. The contributing cause, added since, has had no outside look |
| Tin whiskers on satellite relays | 34 launched, 30 in orbit, 8 on NASA's list | One launch table, NASA's list, one operator's filing | Kimi recounted all three numbers and they hold. 8 is a floor. No rate can be taken from it. Whether whiskers or a weak batch fits better is open |
| The checker | Can a software failure in plain words still get in? | Trial rows from all the reviews, rerun | Yes, it can. A person has to read each row |

To answer: a pull request or an issue that names the row, the source and the words in it.
A row that doesn't hold should say so in its Status, not be removed.
