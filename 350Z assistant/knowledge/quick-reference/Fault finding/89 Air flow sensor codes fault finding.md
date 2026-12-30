# [EM-15] Fault finding, part 1 of 4: Air flow sensor (mass air flow sensor, MAF) codes P0101, P0102, P0103, P010B, P010C, P010D — AIR filter with oil on it (oiled type) fitted, or code right after an air filter change — symptom, causes and checks

Everyday words: MAF code, mass air flow sensor code, P0102, P0101, P010B, won't rev past 2400, code after air filter change.
1. An air filter with OIL on it wets the sensor wire: dry genuine filters in (general advice, not from the manual)
2. Key OFF. Clean BOTH sensors with MAF sensor cleaner only, touch nothing, let them dry fully (general advice, not from the manual)
3. Air cleaner cases closed and tight 5.5 N·m (0.56 kg-m, 49 in-lb), sensors plugged in [EM-15]
4. Clear the code, drive, read again. Back: next stage (general advice, not from the manual)

# [EM-15] Fault finding, part 2 of 4: Air flow sensor (mass air flow sensor, MAF) codes P0101, P0102, P0103, P010B, P010C, P010D — what they mean, safe to drive, easy checks first — symptom, causes and checks

Everyday words: MAF code, mass air flow sensor code, P0102, P0101, P010B, won't rev past 2400, code after air filter change.
- Two sensors, one on each air cleaner case [EM-15]. Bank 1 is the car's right side, bank 2 the left side [EM-22]
- P0102 signal too low, P0103 too high: bank 1. P010C too low, P010D too high: bank 2 [EC-208]
- P0101 (bank 1) and P010B (bank 2): the value does not fit the driving [EC-197]
- P0102, P0103, P010C, P010D: light on at once, engine will not go over 2,400 rpm [EC-208]. P0101 and P010B: light after two trips [EC-48]
- With the 2,400 rpm limit drive only a short way home, no highway (general advice, not from the manual)
1. Air filter or intake work was done just before: key OFF, is the sensor plug of that side clicked in? Look here first (general advice, not from the manual)
2. Air ducts on, clamps tight, hoses on: a leak behind the sensor sets P0102, P010C, P0101 and P010B [EC-208] [EC-197] [EC-213]
3. Ducts crushed, filter unevenly dirty or badly sealed, wrong intake parts [EC-207]
4. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-214]
5. Scan tool: left and right clearly different: suspect the odd one (general advice, not from the manual)

# [EC-197] Fault finding, part 3 of 4: Air flow sensor (mass air flow sensor, MAF) codes P0101, P0102, P0103, P010B, P010C, P010D — test the signal — symptom, causes and checks

Everyday words: MAF code, mass air flow sensor code, P0102, P0101, P010B, won't rev past 2400, code after air filter change.
- Scan tool: air flow with a warm engine in neutral, A/C off: 2.0 - 6.0 g·m/s at idle, 7.0 - 20.0 g·m/s at 2,500 rpm [EC-197]
- Voltmeter: engine computer (ECM) behind the passenger side lower dash panel [EC-103], ECM 77 (L/W, blue with white) bank 1 or ECM 79 (GY/R, gray with red) bank 2, against body ground [EC-207] [EC-211] [EC-213]. Never let the two probes touch [EC-20]
1. Key ON, engine off: about 0.4V [EC-207]
2. Idle, warm: 0.8 - 1.1V [EC-207]
3. 2,500 rpm, warm: 1.4 - 1.7V [EC-207]
4. Rev slowly to about 4,000 rpm: it must rise evenly to about 2.4V [EC-207]
5. Not right: look for crushed ducts, a badly sealed or unevenly dirty air filter, wrong intake parts [EC-207]
6. Unplug the sensor, plug it in again, test again [EC-207]
7. Still wrong: clean or replace the sensor [EC-207], job sheet MAF sensors and throttle bodies

# [EC-205] Fault finding, part 4 of 4: Air flow sensor (mass air flow sensor, MAF) codes P0101, P0102, P0103, P010B, P010C, P010D — test power and wires, what to replace, proof it is fixed — symptom, causes and checks

Everyday words: MAF code, mass air flow sensor code, P0102, P0101, P010B, won't rev past 2400, code after air filter change.
1. Key OFF, sensor unplugged. Key ON. Car side plug, meter from terminal 2 to ground: battery voltage [EC-205]
2. No voltage: connectors E108 and M15, M72 and F102, then the wire to the engine bay fuse and relay box (IPDM E/R) [EC-205]
3. Key OFF, battery minus off, ECM plug off [EC-19]
4. Sensor ground: terminal 3 to ECM 68 (bank 1) or ECM 94 (bank 2): continuity [EC-205]
5. Signal: terminal 4 to ECM 77 (bank 1) or ECM 79 (bank 2): continuity [EC-206]
6. The same wires must have no contact to ground or power [EC-205] [EC-206]. Bad: repair the wire
7. P0101 or P010B with everything good: test the intake air temperature sensor and the fuel tank pressure sensor, both can cause it [EC-197] [EC-206]. Sheets Intake air temperature codes and EVAP electrical codes
8. Refit: sensor bolt only 1.5 N·m (0.15 kg-m, 13 in-lb), inch-pounds [EM-15]. ECM plug on, lever locked [EC-19], battery on, sheet Relearns
9. Clear the codes. Start, wait 5 seconds, read again [EC-209]
10. P0101, P010B: warm engine, drive uphill with much gas and more than 2,000 rpm for 10 seconds, where that is safe and legal [EC-198]
