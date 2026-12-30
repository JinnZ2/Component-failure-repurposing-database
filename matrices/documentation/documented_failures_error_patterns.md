# How the reasoning about failures fails

The tables say how parts fail. This page says how the drawing of a failure went wrong while these tables were made.
18 kinds so far, each with the rows it was seen in: `matrices/documented_failures_error_patterns.csv`.

The checker can see 5 of them, and 4 in part. For the other 9 the drawing looks fine and the report says otherwise,
so somebody has to read. **OK from the checker says nothing about those 9.**

## The drawings

```
REAL                      WE DREW

A     B                   A -> B              near each other, read as tied

A <- PART                 A -> PART           the effect, read as the cause

  /-> B                   A -> B
A --> C                   ^    |              one source, read as a loop
  \-> D                   D <- C

A \                       A -> PART           two inputs, one got lost
   -> PART
B /

VOID -> A -> PART         (nothing)           the start is missing, so all of it was dropped

push -> PART              guard -> PART       what failed to stop it, read as what started it
  guard let it through

PART -> A, fixed by B     B -> PART           the remedy, read back as the cause

PART (made in May)        May -> PART         which units, or when, read as why

A -> twin    PART         A -> PART           borrowed from its lookalike, or from the piece next to it

VOID -> PART (loose)      loose -> PART       the part as its own cause

        /-> gauge 1 \
ice --> --> gauge 2 --> "they agree"          three gauges, one witness
        \-> gauge 3 /

A -?-> PART           A -> PART           "may", read as "did"

PART    -x-   gauge: quiet                    quiet, because nothing reaches the gauge
```

## What the checker does with them

`tools/failure_arrows.py` holds the reader. Each kind it can see has a test that fails on the wrong drawing and passes
on the right one, in `scenario_engine/tests/test_documented_failures.py`.

- An effect drawn as a cause sits downstream of the part, or makes a ring. Rings are allowed in the loops table, and in CAP-023, where the report itself describes one.
- A loop is a loop when the arrows leave the part and come back.
- A state with nothing drawn behind it must say VOID. The step after it stays.
- A guard never makes a row CAUSE by itself.
- A MAY arrow on every way into the part makes the row POSSIBLE CAUSE, not CAUSE.
- A shown arrow needs somebody to have read the report.
- Gauges that share a source upstream count as one witness.
- An answer to what hid a failure needs the report's words, and a report nobody opened can't be called silent.

An agreement between readers, models included, is the same drawing: ask what sits upstream of all of them.

Status: PROPOSED. Written by Claude, 2026-12-24, from reviews by GPT and Gemini and from the owner's words.
