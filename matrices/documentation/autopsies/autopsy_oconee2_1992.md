# Autopsy 2: Oconee Unit 2, 19 October 1992

Row: DIO-009. Report: NRC augmented inspection team report 50-269, 50-270, 50-287 / 92-26, read in part through a page reader.
https://www.nrc.gov/docs/ML1614/ML16148A712.pdf
The row's own link is a 1995 conference paper about the event.

```
FAILED FIRST   battery charger SY-2, running with no battery on its bus
      |        output swings 70 to 215 V DC, surges above 200 V
      v
zener diodes in the breaker failure circuits conduct, as built
      |
      v
relay coils see supply voltage and pick up
      |
      v
both 230 kV switchyard buses lock out; Unit 2 loses offsite power and trips
```

| field | finding |
|---|---|
| part_state | zener diodes: HEALTHY, FED A BAD INPUT |
| failed_first | the charger |
| dead_since | charger: not stated. Diodes: they never failed |
| what_hid_it | PARTIAL: a 1979 letter from the relay maker described this. The change was identified and not made. A similar event at Vermont Yankee in April 1991 was screened out |
| found_by | inspection team, voltage measurements, and a test of the modified circuit |
| left_open | which part inside the charger made the voltage swing. A cracked solder lead on a capacitor in its reference circuit was found afterward |

**Did any zener fail?** No report read says so. They conducted because the voltage was above what they block.

**Check it leaves behind (DERIVED):** a battery also steadies its charger. Before a battery is taken off a live bus, ask what the charger does alone.
