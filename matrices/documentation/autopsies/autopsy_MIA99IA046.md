# Autopsy 3: Boeing 737-232, near Orlando, 15 December 1998

Row: DIO-012. Report: NTSB MIA99IA046. The NTSB address refused, so the text was read in a third-party copy, together with two FAA rules that followed it. Weaker footing than the other three.
Copy: https://accidents.app/summaries/accident/20001211X11596
FAA rules: AD 99-18-17 and AD 99-24-08

```
FAILED FIRST   two faults sitting quietly together:
               the battery had lost electrolyte and run down (17 to 18 V)
               both CR910 blocking diodes were already shorted
      |
      v
auxiliary power unit is started on approach: heavy current
      |
      v
current goes back through the shorted diodes and opens the fuses in both generator control units
      |
      v
both generators drop out; no electrical power
```

| field | finding |
|---|---|
| part_state | diodes: FAILED FIRST, hidden |
| failed_first | battery and both diodes, together |
| dead_since | before the flight. How long is not stated |
| what_hid_it | PERFECT READING: the cockpit meter read about 2 V high, which hid the weak battery. DERIVED: the shorted diodes showed nothing in normal use |
| found_by | tests of both control units after the event |
| left_open | why the diodes shorted |

**What check would have shown it?** The FAA then required one: test the CR910 diodes within 90 days and every 600 flight hours, and service the battery every 750 hours.

**Check it leaves behind (DERIVED):** a blocking diode is only used when something else goes wrong. If nobody tests it on a schedule, the first test is the emergency.
