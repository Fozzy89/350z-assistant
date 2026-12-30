# [EM-22] Fault finding, part 1 of 5: Front oxygen sensor (air fuel ratio sensor 1) codes P0130, P0131, P0132, P0133, P0150, P0151, P0152, P0153, P2A00, P2A03, P1148, P1168 — what they mean, safe to drive — symptom, causes and checks

Everyday words: upstream O2 sensor code, front oxygen sensor, bank 1 sensor 1, bank 2 sensor 1, slow response, P0131, P0153, AFR sensor.
- Sensor 1 sits in the exhaust manifold. Bank 1 is the car's right side, bank 2 the left side [EM-22]
- Bank 1: P0130 signal stuck, P0131 stuck at about 0V, P0132 stuck at about 5V, P0133 too slow, P2A00 shifted to lean or rich, P1148 mixture control does not work [EC-248] [EC-257] [EC-266] [EC-275] [EC-659] [EC-540]
- Bank 2, same order: P0150, P0151, P0152, P0153, P2A03, P1168 [EC-248] [EC-257] [EC-266] [EC-275] [EC-659] [EC-540]
- Light comes on after two trips [EC-49] [EC-52], P1148 and P1168 at once [EC-51]
- You may drive gently if it runs smoothly (general advice, not from the manual). Light FLASHING: slow down, stop soon, sheet Misfire
- P1148 (bank 1, right) or P1168 (bank 2, left): the mixture control of that side does not work. It always comes with another sensor code: repair that one [EC-540]

# [EC-283] Fault finding, part 2 of 5: Front oxygen sensor (air fuel ratio sensor 1) codes P0130, P0131, P0132, P0133, P0150, P0151, P0152, P0153, P2A00, P2A03, P1148, P1168 — easy checks first — symptom, causes and checks

Everyday words: upstream O2 sensor code, front oxygen sensor, bank 1 sensor 1, bank 2 sensor 1, slow response, P0131, P0153, AFR sensor.
1. Heater code P0031, P0032, P0051 or P0052 there too: sheet Oxygen sensor heater codes
2. P0171, P0172, P0174 or P0175 there too: sheet Lean codes first [EC-283]
3. Just after work: right plug on the right sensor, clicked in? Left and right swapped?
- Swapping the two front sensors as a test: allowed only if plugs and part numbers match, exhaust cold, 50.0 N·m (37 ft-lb) [EM-22]; a dropped sensor is trash [EC-256]. Clear the codes, drive, read again. Code moves to the other bank: the bad sensor is the one that NOW sits on the side of the new code; code stays = leak, wiring or fuel on that side. (general advice, not from the manual)
4. Engine cold: look at plug and cable of that side: melted on the exhaust, pulled, water in the plug [EC-668]
5. Engine idling: listen for an exhaust leak before the catalyst (ticking hiss) and an air leak after the air flow sensors [EC-282]. Repair leaks before you buy a sensor
6. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-254]
7. P0133, P0153, P2A00, P2A03: engine cold, loosen the sensor and tighten it again to 50 N·m (5.1 kg-m, 37 ft-lb) [EC-282] [EC-666]

# [EC-255] Fault finding, part 3 of 5: Front oxygen sensor (air fuel ratio sensor 1) codes P0130, P0131, P0132, P0133, P0150, P0151, P0152, P0153, P2A00, P2A03, P1148, P1168 — tests at the plug and wires (multimeter, no scan tool) — symptom, causes and checks

Everyday words: upstream O2 sensor code, front oxygen sensor, bank 1 sensor 1, bank 2 sensor 1, slow response, P0131, P0153, AFR sensor.
1. Key OFF, unplug the sensor. Key ON, engine off. Car side plug, meter from terminal 4 to ground: battery voltage [EC-255]
2. No voltage: 15A fuse number 85 in the engine bay box [EC-250], connectors E12 and F3, then the wire between [EC-255]
3. Sensor side, terminals 3 and 4: 1.8 - 2.44Ω at 25°C (77°F). 3 and 4 must have no connection to 1 and 2 [EC-172]. Wrong: replace the sensor
4. Key OFF and battery minus off, then unplug the engine computer (ECM) [EC-19]
5. Bank 1, continuity: sensor terminal 1 to ECM 57 (L, blue), sensor 2 to ECM 61 (R, red) [EC-256] [EC-251]
6. Bank 2, continuity: sensor terminal 1 to ECM 65 (PU, purple), sensor 2 to ECM 66 (LG, light green) [EC-256] [EC-253]
7. The same wires must have no contact to ground and none to power [EC-256]. Bad: repair the wire, not the sensor
8. ECM plug back on, lever locked fully [EC-19], battery on, then the relearn in the sheet Relearns
- The wire colors are those at the ECM plug

# [EC-248] Fault finding, part 4 of 5: Front oxygen sensor (air fuel ratio sensor 1) codes P0130, P0131, P0132, P0133, P0150, P0151, P0152, P0153, P2A00, P2A03, P1148, P1168 — live values, what to replace — symptom, causes and checks

Everyday words: upstream O2 sensor code, front oxygen sensor, bank 1 sensor 1, bank 2 sensor 1, slow response, P0131, P0153, AFR sensor.
1. Scan tool, engine warm at 2,000 rpm: the signal moves around 2.2V [EC-248]. Stuck near 0V or 5V: wire or sensor [EC-257] [EC-266]
2. P0133, P0153 on a scan tool: short term plus long term fuel trim together must be within ±15% [EC-276]. Outside: look for air leak, exhaust leak, fuel pressure, injector, PCV hose or valve, or air flow sensor first [EC-276]
3. P0133, P0153 with sensor and wires good: test the air flow sensor and the PCV valve before you replace the sensor [EC-285]
4. Power, wires and grounds good, code still comes: replace the sensor of that side [EC-256]
5. Job sheet Oxygen sensors: 50.0 N·m (5.1 kg-m, 37 ft-lb) [EM-22]. A sensor that fell more than 0.5 m (19.7 in) goes in the trash, also a new one [EC-256]
6. New sensor because of P2A00 or P2A03: the old mixture memory must be cleared afterwards [EC-670], see the part about the mixture memory

# [EC-283] Fault finding, part 5 of 5: Front oxygen sensor (air fuel ratio sensor 1) codes P0130, P0131, P0132, P0133, P0150, P0151, P0152, P0153, P2A00, P2A03, P1148, P1168 — clear the mixture memory without a scan tool (self-learning), proof it is fixed — symptom, causes and checks

Everyday words: upstream O2 sensor code, front oxygen sensor, bank 1 sensor 1, bank 2 sensor 1, slow response, P0131, P0153, AFR sensor.
- Needed for P0133, P0153, P2A00 and P2A03, also as a test before buying a sensor [EC-283] [EC-667]
1. Engine warm, key OFF, unplug the air flow sensor of bank 1 (right side) [EC-283]
2. Start, idle at least 5 seconds, engine off, plug it back in [EC-283]
3. Read codes: P0102 must be there, that is wanted. Clear the codes, now it shows none (0000) [EC-283]
4. Idle at least 10 minutes. P0171, P0172, P0174 or P0175 comes, or it starts badly: the mixture is the fault, sheet Lean codes [EC-283]
- Proof, all codes: clear, warm engine, key OFF 10 seconds, restart, drive over 40 km/h (25 MPH) with a steady foot for about 20 seconds [EC-258]
- P0133, P0153: warm engine in neutral, 3,500 to 4,000 rpm for 1 minute, idle 1 minute, 4,000 to 5,000 rpm for 10 seconds, let go, idle 1 minute [EC-276]
- Read again, also pending codes. Two normal trips without the code: fixed (general advice, not from the manual)
