# Autopsy 1: Cirrus SF50, Santa Monica, 27 December 2019

Rows: CAP-001 and RES-012. Report: NTSB WPR20FA051, final, read whole.
https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/100738/pdf

```
FAILED FIRST   the four input capacitors or the diode beside them (short circuit)
      |
      v
100 ohm resistor sees the full 28 V: 0.28 A, 7.84 W, about 7x its rating
      |
      v
wire-wound type does not open; it keeps heating until it flames
      |
      v
cabin side panel burns, then the whole cabin; pilot unhurt
```

| field | finding |
|---|---|
| part_state | capacitors: UNDETERMINED. Resistor: HURT BY SOMETHING ELSE |
| failed_first | capacitors or diode; the report does not say which |
| dead_since | not stated here. Cards on two earlier aircraft of the type had already burned the same way, both measured short across the capacitors |
| what_hid_it | READ, SILENT. The 5 A breaker and the missing fuse are what failed to stop it, not what hid it |
| found_by | flammability tests on cards made to short, and the two burned cards |
| left_open | which part shorted, which card started it, and which resistor type sat in the seat 4 card |

**What should have cut the current?** Nothing on the card could. The capacitor's maker says to add a fuse where a short could cause fire.

**Probable cause as the report gives it:** "The improper design of the audio interface system, which caused an electrical short circuit that led to a ground fire."

**Check it leaves behind (DERIVED):** for each small part behind a large breaker, ask what current it draws when shorted. If that is below the breaker, the breaker is not protecting it.
