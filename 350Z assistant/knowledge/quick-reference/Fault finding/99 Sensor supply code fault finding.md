# [EC-514] Fault finding, part 1 of 3: Shared 5 volt sensor supply code P0643, one shorted sensor sets many codes — meaning, how it feels — symptom, causes and checks

Everyday words: P0643, sensor power supply circuit, 5V reference shorted, 5 volt reference low, many codes at once, no throttle response.
- The computer feeds groups of sensors with 5 volts. One shorted sensor or wire pulls the shared supply down and good sensors seem bad too [EC-514]
- P0643 in this car: accelerator pedal sensor 1, both throttle bodies, cam sensor and exhaust cam sensor of bank 1 (right side), power steering pressure sensor [EC-514] [EC-518]
- Light at once [EC-50]. The throttle stays at about 5 degrees: engine idles a little high, pedal does nothing [EC-514]. Do not drive on the road; move it off the road or tow it (general advice, not from the manual)
- Codes that come with it, such as P0122, P0222, P0340, P1078, P2122, P2135 or P0550: do not buy those parts. Repair P0643 first, clear, read again [EC-229] [EC-394] [EC-502]
- A second group has its own supply and does NOT set P0643: crank sensor, cam and exhaust cam sensor of bank 2 (left side), pedal sensor 2, tank pressure sensor, A/C pressure sensor. See P0451, P0452, P0453, P0335, P0345 [EC-454] [EC-391]

# [EC-517] Fault finding, part 2 of 3: Shared 5 volt sensor supply code P0643, one shorted sensor sets many codes — find the shorted part — symptom, causes and checks

Everyday words: P0643, sensor power supply circuit, 5V reference shorted, 5 volt reference low, many codes at once, no throttle response.
1. What was worked on last? Look there first for a trapped or melted wire (general advice, not from the manual)
2. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-517]
3. Key OFF, unplug the accelerator pedal sensor. Key ON, car side plug, meter from terminal 6 to ground: about 5V [EC-518]
4. 5V there now: test the pedal sensor, sheet Throttle codes. Bad: whole pedal assembly [EC-518] [EC-519]
5. Not 5V: leave the meter on it. Key OFF, unplug ONE part, key ON, look, plug it back, next one: power steering pressure sensor, cam sensor right, exhaust cam sensor right, throttle body right, throttle body left (general advice, not from the manual)
6. The 5V comes back with one part unplugged: that part, or water in its plug, is the short (general advice, not from the manual)
7. Nothing brings it back: a wire. Key OFF, battery minus off, ECM plug off [EC-19]. These may not touch ground or power [EC-518]: ECM 99 (L, blue) to pedal terminal 6 [EC-516]; ECM 44 (B, black) to right throttle terminal 6, ECM 43 (OR/L, orange with blue) to left throttle terminal 6 [EC-516]; ECM 60 (R/L, red with blue) to terminal 1 of cam sensor, exhaust cam sensor (right) and power steering sensor [EC-516]

# [EC-519] Fault finding, part 3 of 3: Shared 5 volt sensor supply code P0643, one shorted sensor sets many codes — repair and proof — symptom, causes and checks

Everyday words: P0643, sensor power supply circuit, 5V reference shorted, 5 volt reference low, many codes at once, no throttle response.
1. Throttle body bad: replace it, then throttle closed and idle air volume learning [EC-519]. Job sheet MAF sensors and throttle bodies
2. Pedal bad: new pedal assembly, then pedal released, throttle closed and idle air volume learning [EC-519]. Job sheet Accelerator pedal
3. Cam sensors: job sheet Camshaft and crankshaft sensors. Power steering sensor: sheet Power steering pressure code
4. Wire bad: repair it, tape it, tie it away from heat and moving parts (general advice, not from the manual)
5. All plugs back on, ECM lever fully locked [EC-19], battery on, sheet Relearns
6. Clear ALL codes. Start, idle a second, read [EC-514]. P0643 must stay away
7. Codes that now come back alone are real: treat them one by one, sheet Several codes at once
8. Test the pedal in neutral before you drive (general advice, not from the manual)
