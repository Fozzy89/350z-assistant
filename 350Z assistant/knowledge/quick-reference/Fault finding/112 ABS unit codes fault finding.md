# [BRC-97] Fault finding, part 1 of 4: ABS codes for power supply, control unit, pump motor, relay, valves and engine signals — what the code means, what to do first — symptom, causes and checks

Everyday words: C1109, C1110, C1111, C1114, C1120, C1121, C1122, C1124, C1126, C1130, C1147, C1153, ABS pump motor code, ABS module bad, ABS solenoid.
- C1109: supply voltage too low [BRC-97]. C1110: control unit faulty inside [BRC-97]. C1153: control unit, too much or too little pressure [BRC-98]
- C1111: pump motor or its relay. C1114: main relay of the valves [BRC-97]
- C1120 to C1127: one of the eight valves in the ABS unit [BRC-97].
- ASK FIRST: does a VDC OFF light come on at key ON? Yes: valve test part. No: power test part. The ABS parts differ [BRC-54]
- C1147, C1148, C1149, C1150: the extra valves of cars with VDC [BRC-98]
- C1130 to C1136: the ENGINE has a fault; read the engine codes, repair that first, then clear both [BRC-107] [BRC-54]
- U1000: communication, sheet Communication codes, before all others [EC-87]
- Normal brakes work, ABS does not. With the red BRAKE light on as well: check the fluid and do not drive fast (general advice, not from the manual)
1. Battery test and terminals, charging voltage: a weak battery causes C1109 and others [BRC-121]. Sheet Battery light
2. Clear, drive at 30 km/h (19 MPH) or more for 1 minute, read [BRC-96]. Not back: write it down and watch
3. Unplug and look: water, green or bent pins at the control unit and the ABS unit [BRC-113]
4. Do the power test in the next part before you believe that a unit is bad

# [BRC-64] Fault finding, part 2 of 4: ABS codes for power supply, control unit, pump motor, relay, valves and engine signals — power test, ONLY cars WITHOUT VDC (light TCS OFF or ABS only). Light says VDC OFF: next part, plug B114 — symptom, causes and checks

Everyday words: C1109, C1110, C1111, C1114, C1120, C1121, C1122, C1124, C1126, C1130, C1147, C1153, ABS pump motor code, ABS module bad, ABS solenoid.
- The control unit and the ABS unit are one piece in the engine bay, plug E51 [BRC-64]
1. Key OFF, plug E51 off. Terminals 1 and 15 to ground: battery voltage, always [BRC-65]
2. Terminal 29: battery voltage with key ON, 0 V with key OFF [BRC-64]
3. Terminals 16 and 30 to ground: continuity [BRC-64]
4. Missing: big fuses at the battery, fuse for ABS, wires, ground bolt. Sheet Fuses and relays
5. All right, but C1111, C1114 or C1120 to C1127 comes back: replace the unit [BRC-65]
6. C1110 or C1153 comes back alone: replace the unit [BRC-63] [BRC-67]
- Replacing: sheet ABS VDC unit and sensors, then bleed the brakes. A used unit must have the same part number (general advice, not from the manual)

# [BRC-129] Fault finding, part 3 of 4: ABS codes for power supply, control unit, pump motor, relay, valves and engine signals — power test, cars WITH VDC (light VDC OFF) — symptom, causes and checks

Everyday words: C1109, C1110, C1111, C1114, C1120, C1121, C1122, C1124, C1126, C1130, C1147, C1153, ABS pump motor code, ABS module bad, ABS solenoid.
- Three parts: control unit behind the right side of the dash (plug B114), ABS unit in the engine bay (plugs E49, E50), relay box (plugs E47, E48, E222) [BRC-129] [BRC-106] [BRC-113] [BRC-116]
1. B114 off: terminal 1 to ground: battery voltage with key ON and OFF [BRC-121]. Terminals 28 and 29 to ground: continuity [BRC-121]
2. C1111: relay box plug E48 off, meter from terminal 10 to ground: battery voltage [BRC-116]. C1114: terminal 9: battery voltage [BRC-118]. None: the big fuse or wire from the battery
3. C1111, wires B114 to relay box E47: 20 to 4 and 7 to 8 [BRC-117]. C1114: 2 to 5 and 36 to 7 [BRC-118]
4. Pump motor: battery voltage to terminal 12 of relay box plug E222: it must run. Never longer than 4 seconds [BRC-117]
5. The relays are tested on the bench [BRC-123], better by a shop. Relay bad: replace the relay box [BRC-117]
6. Relay good and motor dead or code back: replace the ABS unit [BRC-117]
7. C1110 or C1153 comes back: replace the control unit [BRC-107] [BRC-121], then the steering angle zero setting with a scan tool [BRC-129]

# [BRC-114] Fault finding, part 4 of 4: ABS codes for power supply, control unit, pump motor, relay, valves and engine signals — valve test, cars WITH VDC, C1120 to C1127, C1147 to C1150 — symptom, causes and checks

Everyday words: C1109, C1110, C1111, C1114, C1120, C1121, C1122, C1124, C1126, C1130, C1147, C1153, ABS pump motor code, ABS module bad, ABS solenoid.
- Key OFF, plug B114 off. Measure ohms from each terminal of the car side plug to body ground [BRC-114]:
1. Terminals 5, 6, 26, 49, 50, 53: 6.0 – 11 Ω [BRC-114]
2. Terminals 3, 4, 25, 52, 54, 55: 3.0 – 5.0 Ω [BRC-114]
3. All right: do the power test of the control unit [BRC-114]
4. One wrong: test the wire from B114 to plug E49 at the ABS unit: 26 to 3, 5 to 1, 6 to 7, 53 to 5, 55 to 15, 3 to 14 [BRC-115]
5. 4 to 17, 25 to 16, 49 to 26, 50 to 25, 54 to 28, 52 to 27 [BRC-115]
6. Wires good: replace the ABS unit [BRC-115], sheet ABS VDC unit and sensors. Wires bad: repair them
7. All plugs on, clear, drive at 30 km/h (19 MPH) or more for about 1 minute, all lights off, read again [BRC-96]
8. First drive: test the brakes slowly on an empty road (general advice, not from the manual)
