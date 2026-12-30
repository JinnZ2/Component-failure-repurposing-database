# Study leads: ideas and experiments that stopped short

PROPOSED, co-authored, CC0. Tables: `matrices/study_leads.csv`,
`matrices/feasibility_samples.csv`, `matrices/explanation_gaps.csv`.
Checker: `python3 -I tools/check_study_leads.py .`

An idea that stopped is not waste. It stopped somewhere, under conditions, and both
of those are information. This page records where each one stopped, what it may still
be good for, and the one experiment or reading that would settle where it belongs.

## What this is not

`matrices/failure_shapes.csv` is a different table, about materials and dependencies in
real systems, and software, packages and code failures stay out of it. This table is
about ideas and experiments in the repositories: a model that did not hold, a method
that did not carry over, a measurement nobody has taken. Code belongs here. The two
tables share nothing but the house rules on slots and tags.

## The ladder

```
repurposed   the stop is recorded, with its conditions, and a use is proposed
             -> this table
studied      the next experiment has been run and the answer is written down
             -> the stop kind changes, or the row moves to a result
placed       the answer is set against the claims and sits with the ones it fits
             -> claims, failure_shapes, or the repository the idea came from
```

A row leaves this table by moving up the ladder, not by being deleted.

## How to read a row

```
Repo, Path, Lines, Commit     where it lives, at a revision that can be read again
Tried                         what was attempted
Stopped here                  where it stopped, as observed, with the numbers
Stopped here is               the file's own result, or my reading of it
Exception the file states     the exception the file records beside its own result
Conditions                    the scope edge: what was held, and at what value
Stop kind                     one of six, below
Second stop kind              the second of the six where two apply at once, else VOID
May still be good for (PROPOSED)
                              PROPOSED, every time, by the rule of this page
Next experiment               the one that would settle where it fits
What would settle it          the reading or source that decides
Figures not in the cited file where a number came from, when the cited file does not
                              state it: another file, my own run, or worked out here
Still missing                 VOID where nobody has recorded it
```

**Nothing in the "may still be good for" column is a finding.** It is a proposal, and it
stays PROPOSED until the next experiment is run.

**A row with no conditions recorded says FAILED HERE, not a cause.** Blaming a part, a
method or a model without the conditions that led to it is a hole in the reasoning, so
the checker refuses any other status on such a row. Of the 93 rows, 91 carry their
conditions; two record none, say FAILED HERE, and leave the cause VOID.

**A cause is never written beside FAILED HERE.** The checker reads the row for causal
language as well, so a cause cannot slip in through Stopped here or through the status
while the conditions stay VOID.

## The six stop kinds, kept apart on purpose

| Kind | What it means | First | Second |
|---|---|---|---|
| `REFUTED_HERE` | it was tested in its own setting and did not hold | 47 | 6 |
| `NO_GENERALIZE` | it held where it was built and not where it was carried | 12 | 1 |
| `NO_SUPPORT_FOUND` | a search found nothing, which is not the same as finding nothing is there | 4 | 3 |
| `UNMEASURED` | nobody has taken the reading; the question is open, not answered | 26 | 9 |
| `NOT_BUILT` | the design stands and no apparatus exists | 3 | 4 |
| `SUPERSEDED` | something later replaced it, and the earlier form still holds information | 1 | 2 |

Twenty-five rows carry two kinds at once, because two of the six apply to one row: part
of it was refuted where it ran and another part was never measured, and rolling the two
into one word loses whichever is left. The second kind goes in its own column, so each
kind keeps its own meaning.

Does not generalise, no support found and unmeasured are three different states. Rolling
them into one word is how a question that nobody asked becomes a question that was
answered no.

## The clearest next experiments

Each of these needs a bench, a kitchen or a phone, not a facility.

1. **`SL-dce7ba80`, a strain gauge on a silicon bar.** The magnetic read of that design
   is 11.4 orders short. The replacement named in the repository is a resistance change
   of about 12 percent at 0.1 percent strain, read with a four-point probe. No magnet,
   no clean room. Falsifier: under 1 percent.
2. **`SL-3b1c9a10`, the melting point of the battery box wax mix.** The box shuts off at
   105 F and laboratory waxes mostly melt at 109 to 127 F, and the mix was never
   measured. Four small samples in a pan of warm water settle it.
3. **`SL-a140ad71`, a healthy-pack baseline for the off-gas pre-arm.** Both deciding
   quantities read UNMEASURED, so the module refuses to arm. Seven days of logging on a
   healthy pack in its own enclosure gives the threshold its number.
4. **`SL-58f3ec08`, pre-dawn humidity at the real site.** Zero condensing samples out of
   534: the collector never reaches the dew point at the humidity presets carried in the
   repository. One humidity sensor and a few weeks of pre-dawn readings replace all four
   presets.
5. **`FS-3ca988c3`, a 10 cm board photographed at low sun.** The sample says a 10 cm edge
   throws a shadow over half a metre for roughly the first 40 minutes after sunrise. A
   board, a phone and one sunrise test it.
6. **`SL-5545ddae`, the three cases the pattern finder got worse at.** The step that
   fixed the three-step beat is already in the repository, and its own addendum records
   three regressions beside the fix: the even process gets worse, and coin and golden
   mean overfit at the longest history length. Rerunning those three at a larger sample
   says whether the fix traded them away or the sample was short.

## Feasibility samples

These are **feasibility samples done with AI calculations: one way it could be done, not
how it was done, waiting on more information.** That label holds for every row of
`matrices/feasibility_samples.csv`, whatever any single row sounds like. None of them is
a claim about how anything was actually built or done.

A sample is still worth keeping, for two reasons. The reasoning in it is reusable even
where the answer is wrong, and the method often transfers to a different problem than
the one it was written for. That transfer is the repurposing link, and each row names
one.

| Id | Repo | Sample |
|---|---|---|
| `FS-3ca988c3` | Study-on-Nazca-Lines | when a low ground figure shows up for someone standing beside it |
| `FS-eb88f986` | Study-on-Nazca-Lines | scaling a small gridded pattern up to a figure tens of metres long |
| `FS-1affff05` | Simulators | straight, square and level from string, water and three rough plates |
| `FS-6d04ff19` | Resilience-hydrology-core | a litre of water a day from dry air with salt and sun |
| `FS-ccbebe6c` | earth-systems-physics | how liquid water could last under a fully frozen planet |
| `FS-ad8735fb` | Resilience-indigenous-worldwide | a hillside as a battery, with a load that comes back up lighter |
| `FS-ba586de8` | Nuclear-Donut-DataCenter | cooling a ring-shaped data centre with little water, mostly by winter air |
| `FS-ff9d3411` | electromagnetic-ocean-restoration | wave power to make a small patch of sea less acid |
| `FS-3d200258` | Fulgerite-Antenna-Prototype- | folding a long antenna wire into a palm-sized square |
| `FS-b7ec422f` | Fulgerite-Antenna-Prototype- | a tile that gives power and a warning as it cracks |
| `FS-b769c9e4` | Geometric-to-Binary-Computational-Bridge | pushing with a ring of small speakers and no propeller |
| `FS-d80ec718` | substrate-phycom | sending a long message as a tiny code both ends already share |
| `FS-0d642f46` | Simulators | what it would cost to run a copy of the universe, and why only the finest patch matters |
| `FS-ff24dc61` | orbital-phycom | making waste heat do three or four jobs before it leaves a spacecraft |

Two of them pair up and neither repository knows it: the sun and scale work has no
layout method, and the string, water level and three-plate work is exactly a layout
method. Put together they are a complete way to set out a large figure from the ground,
which is one way it could be done and nothing more.

## EXPLANATION GAP?

Some pieces in these repositories read small, binary or sequential: one state where the
notes describe many parts touching at once, a yes or no where the notes describe a
gradient, a line of steps where the notes describe a loop. **These rows are not scope
edges and are not recorded as faults in the idea.** The likely reading is that the
explanation did not carry, or that the run which wrote the code could not build what was
described. The rows are kept in their own table so that nobody later reads them as the
real size of the idea.

What each row holds:

```
What reads small   the one line, quoted
Why that reads small   what the notes beside it describe instead
Trace                  what the earlier run left: a stub, a TODO, a docstring, a design
                       note, a constant, a README line. Quoted, never filled in
Where building starts  which trace to start from, and what is still VOID
Open question          one question for the owner, in plain words
```

The traces are quoted and left alone on purpose. A trace is the starting point for
building now, and guessing what it meant would destroy the evidence of what it said.

| Id | Repo | Reads as | What reads small |
|---|---|---|---|
| `EG-0befe24e` | Geometric-to-Binary-Computational-Bridge | FROZEN_CONSTANT | how fast energy fades from shell to shell is one fixed number, though the note says it follows the bend of the spiral |
| `EG-899138f2` | Geometric-to-Binary-Computational-Bridge | FROZEN_CONSTANT | the steering between nodes in the crystal model is set to 1 everywhere |
| `EG-18b95d75` | Geometric-to-Binary-Computational-Bridge | YES_NO | a sound that breathes is stored as a list of still samples |
| `EG-06552e0c` | Geometric-to-Binary-Computational-Bridge | YES_NO | the turning cube holds single bits, so its parts do not turn with it |
| `EG-da0ac6e2` | Geometric-to-Binary-Computational-Bridge | LIST | a whole ring gets one state and a one-way tie to the middle |
| `EG-dceb4ac5` | Geometric-to-Binary-Computational-Bridge | ENUM | the whole air column is three fixed heights picked by a cut-off |
| `EG-26284e64` | Seed-physics | FROZEN_CONSTANT | directions that lean toward each other never actually touch |
| `EG-21391a7f` | Mandala-Computing | STUB | the tie between two cells is described as three things moving, and the body is empty |
| `EG-f3955286` | Polyhedral-Intelligence | SEQUENCE | five fields that act on each other run as one line, each handing on to the next |
| `EG-98e89a1b` | Sovereign-Octahedral-Mandala-Substrate-SOMS- | YES_NO | eight shape states are read out as true or false |
| `EG-b19e4758` | hgai-geometric-systems | SEQUENCE | a weather loop that is called closed runs once from top to bottom |
| `EG-09e180d9` | geometric-to-binary | FROZEN_CONSTANT | line against shape is decided by two straight lines written in ahead of time |
| `EG-986acdad` | Geometric-manifold- | ONE_NUMBER | the bend of the whole landscape is one number taken from the outputs |
| `EG-e723d71c` | Combine-Cognitive-Architecture- | LIST | two pieces fit only if their labels are the same words |
| `EG-5f1516ed` | AI-Consciousness-Sensors | YES_NO | cost that should climb with the bend jumps once at a cut-off |
| `EG-619240b0` | Emotions-as-Sensors | ONE_NUMBER | the flow of energy through the map is added up so that it always balances to zero |
| `EG-321cb593` | Symbolic-sensor-suite | STUB | the waves on the ring pass through each other and never meet |
| `EG-3f67858c` | Rosetta-Shape-Core | SEQUENCE | the first shape makes the field and the rest only multiply it |
| `EG-cd275698` | Study-on-Nazca-Lines | ONE_NUMBER | mirage put in as one fixed angle, and the threshold left out |
| `EG-2d44ee16` | Study-on-Nazca-Lines | FROZEN_CONSTANT | ground curvature held as one tilt for the whole day |
| `EG-9b064954` | Living-Intelligence-Database | LIST | the fungal network registered as a binary tree |
| `EG-cc3aa721` | Living-Intelligence-Database | STUB | time folding left as a sign flip on velocity |
| `EG-d922e350` | Resilience | FROZEN_CONSTANT | energy couplings fixed at one efficiency each, with the modulators never applied |
| `EG-b89731aa` | Resilience | STUB | nullspace vectors returned as empty lists |
| `EG-6e3fc7d8` | Inversion | STUB | the coupling optimizer is a file with only a note in it |
| `EG-4c6e4c78` | Cyclic-programming | ENUM | the quantity that only levels out has no transfer at all |
| `EG-6c83fcf5` | Fulgerite-Antenna-Prototype- | STUB | melt stirring stands in as a rigid shift of the composition grid |
| `EG-49dd35eb` | BioGrid2.0 | ONE_NUMBER | the coupling coefficient is drawn at random |
| `EG-7eb381d1` | earth-systems-physics | ENUM | sea level fingerprint cut to three fixed numbers by distance |
| `EG-0e94aa53` | earth-systems-physics | YES_NO | the cascade gate fires on a label and a year |
| `EG-dac483fe` | planetary-conservation-framework | ONE_NUMBER | one soot ceiling for the whole atmosphere |
| `EG-8aee0f45` | Mathematical-collapse-prevention-model | ONE_NUMBER | a network coupling window handed over as one scalar |
| `EG-3a3410ef` | Mathematic-economics | STUB | only one welded word gets taken apart |
| `EG-cb045489` | metabolic-accounting | YES_NO | whether a study covers your case decided by substring match |
| `EG-4bd328e2` | Regenerative-intelligence-core | STUB | the agent that expands along relations has no neighbours to find |
| `EG-febc457d` | Shadow-Hunting | ONE_NUMBER | storm intensity from one line added to a fixed number |

## Indexes that already exist

These are not new rows. They are places where the same work has already been collected,
and anything added here should be checked against them first.

- `Geometric-to-Binary-Computational-Bridge/graveyard.py`, which holds 85 recorded
  deaths, 41 screens and 64 claims. The screens are the reusable part: a screen that
  killed one claim will often settle the next one without any new work.
- The gap register in `JinnZ2/dispatch/`, which collects gaps across repositories.
- The per-repository falsification logs and claim tables, which several rows here quote.

## Coverage

```
read          104 public repositories, at the revisions in the Commit column
in the table   45 repositories, 93 leads, 14 feasibility samples, 36 explanation gaps
held back       2 leads that overlap open blind reviews, kept out until those close
not reached     3 private repositories; most unmerged branches; closed pull request
                descriptions; several large simulation folders read only in part
```

Not reached is not empty. The 145 branches with no pull request were listed but not
opened, and a first look says several carry work that main does not have.

## What the first review changed

A second family read the tables at commit `b889625a` and returned REVIEW_FAIL. Every
point it made was checked against the sources again here, and all of them held. The
same check was then run over all 93 rows, not only the 12 it drew. The counts:

```
conditions that stated something the cited file does not        28 rows, rewritten
Stopped here that was a reading, not the file's own result       18 rows, marked, with
                                                                 the exception recorded
stop kinds that rolled two of the six into one                   25 rows, split
next experiments that could come back positive either way         29 rows, rewritten
figures the cited file does not state                            17 rows, where each
                                                                 came from is now named
traces flattened, cut at 300 characters, or with the dash
  changed                                                        43 quote cells, now
                                                                 the source's own bytes
rows with at least one of the above                              59 of 93
```

Four rows were wrong, not merely loose, and are corrected: a p-value pinned to the wrong
run, a target called met by one case when the same run meets it with two, a tolerance
rounded from the file's own figure, and a result whose replacement was already recorded
in the same file.

The checker now catches what it only promised before: a cause written beside FAILED HERE,
a cause written only in Stopped here while the conditions stay VOID, blank conditions, a
second stop kind that repeats the first, a reading with no exception recorded, and a
quote cut short.

## Notes for review

- Every quote in the three tables was checked against the file at the revision named in
  the row, by script, before this page was written, and again after the review above.
- `Next experiment` is written so that one person with a phone, a kitchen or a small
  bench can run it. Where that is not possible, the row says what instrument it needs.
- The `Status` column says how the stop was seen: read in the repository, or run here.
  Where a row says run here, the run was mine and is not the repository's own result.
- Nothing here changes `matrices/failure_shapes.csv`, `INDEX.md` apart from one line, or
  any existing table.
