# [EC-502] Fault finding, part 1 of 2: Power steering pressure sensor code P0550 — meaning, first checks — symptom, causes and checks

Everyday words: P0550, power steering pressure switch, idle drops when turning the wheel, stalls when parking.
- The sensor sits on the high pressure tube of the power steering. The computer raises the idle with it when you turn the wheel [EC-502]
- P0550: its signal is too low or too high. The check engine light does NOT come on [EC-502]. Safe to drive; the idle may drop when you turn the wheel while standing (general advice, not from the manual)
1. P0643 there too: repair that first [EC-502], sheet Sensor supply code
2. Engine off, look at the plug near the alternator [EC-506]: loose, full of oil? A leak there: sheet Power steering fluid
3. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-505]
4. Key OFF, unplug it. Key ON, car side plug, meter from terminal 1 to ground: about 5V [EC-506]. None: wire to the engine computer (ECM) 60 (R/L, red with blue), shared with the cam sensors of bank 1 (right) [EC-504]

# [EC-19] Fault finding, part 2 of 2: Power steering pressure sensor code P0550 — wire and sensor test, proof — symptom, causes and checks

Everyday words: P0550, power steering pressure switch, idle drops when turning the wheel, stalls when parking.
5. Key OFF, battery minus off, ECM plug off [EC-19]. Terminal 3 to ECM 96 (P/L, pink with blue), terminal 2 to ECM 87 (Y, yellow): continuity, no contact to ground or power [EC-506] [EC-504]
6. All plugged in, engine idling: voltage at ECM 87 against body ground: 0.4 - 0.8V with the wheel still, 0.5 - 4.5V while turning [EC-507]. A scan tool that shows the signal does the same job
7. Wrong value with good wires: replace the sensor [EC-506]. System open: catch the fluid, refill and bleed, sheet Power steering fluid. The manual prints no torque for this sensor [PS-33]
8. Clear, start, idle 5 seconds, read, also pending codes [EC-502]
