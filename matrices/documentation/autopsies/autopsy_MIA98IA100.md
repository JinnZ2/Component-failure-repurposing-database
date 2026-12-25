# Autopsy 4: ATR-42-300, near Fort Myers, 10 March 1998

Row: DIO-013. Report: NTSB MIA98IA100, final, read whole.
https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/38410/pdf

```
FAILED FIRST   a wire lug on the No. 1 generator, improperly installed
      |        second flight after that generator was changed
      v
No. 1 generator drops out; R3, CR3 and CR17 fail in its control unit
      |
      v
overvoltage stands at No. 1. The crew sees a fault light and resets
      |
      v
its contactor closes for a moment; No. 2 generator goes off line
      |
      v
main battery, already run down, is gone within a minute
```

| field | finding |
|---|---|
| part_state | diode CR17: HURT BY SOMETHING ELSE |
| failed_first | the field excitation return wire lug |
| damaged_by | the loose wire. The maker's test showed that separating it makes CR17, CR3 and R3 fail |
| dead_since | CR17: same event, after the lug. The battery was already run down; a faulty engine start switch was found later |
| what_hid_it | the crew had one fault light. The report describes no cockpit sign that overvoltage was still there |
| found_by | bench tests of both control units, and tests at the maker |
| left_open | the first lug was not available to examine. The overvoltage passing to No. 2 is the maker's proposed scenario |

**What did the crew see before the reset?** The No. 1 generator fault light, after about 20 minutes at 15,000 feet. The report mentions nothing else.

No. 2 was never broken: it and its control unit tested normal.

**Check it leaves behind (DERIVED):** a reset connects the sick side to the healthy side. Before a reset, ask what is still standing on the side that failed.
