# [DI-19] Fault finding, part 1 of 3: Fuel gauge stuck, reads empty with a full tank, jumps, or the distance to empty is blank — normal, not a fault — symptom, causes and checks

Everyday words: fuel gauge not working, gas gauge wrong, reads half when full, low fuel light on with full tank, DTE dashes.
- Do not trust it: fill up early until it is repaired (general advice, not from the manual)
1. The needle moves a little in turns, on hills and when braking [DI-19] [DI-22]
2. Refueling with the ignition ON: the needle climbs very slowly. Switch the ignition off to refuel [DI-22]
3. Car parked on a slope: read it on level ground [DI-22]
4. Distance to empty (DTE) blinks below about 10 L (10-5/8 US qt) and shows dashes below about 8 L (8-1/2 US qt) [DI-28]. After a battery disconnect it shows dashes for 30 seconds [DI-28]

# [DI-15] Fault finding, part 2 of 3: Fuel gauge stuck, reads empty with a full tank, jumps, or the distance to empty is blank — find the fault — symptom, causes and checks

Everyday words: fuel gauge not working, gas gauge wrong, reads half when full, low fuel light on with full tank, DTE dashes.
1. Do the built-in gauge test, see the sheet Gauges wrong or dead. Fuel needle does not move: replace the gauge cluster [DI-15]
2. Scan tool that reads the meter unit: full is about 74 liters, three quarters 61, half 42, a quarter 22, empty 8 [DI-20]. Tool and needle do not match: cluster [DI-20]
3. The tank has TWO senders, wired one after the other: a main one on the fuel pump and a second one. A bad wire at either one makes the whole reading wrong [DI-20] [DI-21]
4. Half when full, or empty when full: suspect one of the two senders or its wire. Look for a torn or squashed wire before you buy parts [known issues]
- Gauge wrong but the tank is really FULL: drain about 20 L (5-1/4 US gal) before any cover is opened [FL-4]. Senders come out of the tank: no sparks or flames, fresh air, extinguisher, fuel pressure released [FL-3], sheet Fuel level sensors

# [FL-4] Fault finding, part 3 of 3: Fuel gauge stuck, reads empty with a full tank, jumps, or the distance to empty is blank — measuring the senders and their wires — symptom, causes and checks

Everyday words: fuel gauge not working, gas gauge wrong, reads half when full, low fuel light on with full tank, DTE dashes.
- Tank full: drain about 20 L before a cover is opened [FL-4]
5. Resistance: main sender terminals 2 and 5 about 3 Ω full, about 80 Ω empty. Second sender terminals 1 and 2 about 3 Ω full, about 43 Ω empty [DI-23]
6. Wires, all plugs off: M49 terminal 28 to B28 terminal 1 [DI-20], B28 terminal 2 to B27 terminal 2, B27 terminal 5 to M49 terminal 36. Contact end to end, none to ground [DI-21]
7. Never gets to full and falls slowly while driving: sender. Needle hangs at one place: the float arm touches something in the tank [DI-22]
8. All good: the A/C and gauge amplifier (unified meter and A/C amp.) [DI-21]
9. Work at the senders: gasoline vapor, see the sheet Fuel level sensors. Codes P0461, P0462, P0463: see the sheet Fuel level codes
