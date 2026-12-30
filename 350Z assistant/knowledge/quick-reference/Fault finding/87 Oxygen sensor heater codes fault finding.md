# [EC-165] Fault finding, part 1 of 3: Heater circuit codes of the front and rear oxygen sensors: P0031, P0032, P0051, P0052, P0037, P0038, P0057, P0058 — what they mean, safe to drive, easy checks first — symptom, causes and checks

Everyday words: O2 heater code, oxygen sensor heater circuit, P0031, P0051, P0037, P0057, heater circuit low, bank 1 sensor 2 heater.
- Each exhaust sensor has a small electric heater. The code means its current is wrong: wire, fuse or sensor [EC-165] [EC-173]
- Front sensor (air fuel ratio sensor 1): P0031 low, P0032 high: bank 1. P0051 low, P0052 high: bank 2 [EC-165]
- Rear sensor (heated oxygen sensor 2): P0037 low, P0038 high: bank 1. P0057 low, P0058 high: bank 2 [EC-173]
- Bank 1 is the car's right side, bank 2 the left side [EM-22]
- Check engine light comes on after two trips [EC-48]
- Safe to drive to the repair, you will hardly feel it (general advice, not from the manual)
1. Several of these codes on both sides at once: think of the shared 15A fuse number 85 in the engine bay box, not of four bad sensors [EC-171] [EC-180] [EC-166]
2. Only one code: engine cold, look at that sensor's cable and plug: melted, torn, water, half clicked in (general advice, not from the manual)
3. Came after exhaust or gearbox work: a plug was forgotten or a cable trapped (general advice, not from the manual)
4. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-170]

# [EC-171] Fault finding, part 2 of 3: Heater circuit codes of the front and rear oxygen sensors: P0031, P0032, P0051, P0052, P0037, P0038, P0057, P0058 — electrical tests at the plug (multimeter, no scan tool needed) — symptom, causes and checks

Everyday words: O2 heater code, oxygen sensor heater circuit, P0031, P0051, P0037, P0057, heater circuit low, bank 1 sensor 2 heater.
- Front and rear have DIFFERENT pin numbers
1. Key OFF, unplug the sensor. Key ON, engine off. Measure the car side plug to ground: battery voltage at terminal 4 of the front sensor [EC-171], at terminal 2 of the rear sensor [EC-180]
2. No voltage: 15A fuse, connectors E12 and F3, then the wire [EC-171] [EC-180]
3. Key OFF. Heater resistance in the sensor itself, at 25°C (77°F): front sensor terminals 3 and 4: 1.8 - 2.44Ω [EC-172]; rear sensor terminals 2 and 3: 3.4 - 4.4 Ω [EC-181]
4. Front: 3 and 4 must have no connection to 1 and 2 [EC-172]. Rear: 1 and 4 must have no connection to any other pin [EC-181]
5. Wrong: replace the sensor [EC-172] [EC-181]
6. Good: key OFF, battery minus off, unplug the engine computer (ECM) [EC-19] and test the control wire for continuity:
7. Front, sensor terminal 3 to ECM 1 (W/R, white with red) bank 1, or ECM 5 (GY/L, gray with blue) bank 2 [EC-171] [EC-167] [EC-169]
8. Rear, sensor terminal 3 to ECM 17 (P, pink) bank 1, or ECM 33 (PU/W, purple with white) bank 2 [EC-181] [EC-176] [EC-178]
9. The same wire must have no contact to ground or power [EC-171] [EC-181]. Bad: repair the wire

# [EM-22] Fault finding, part 3 of 3: Heater circuit codes of the front and rear oxygen sensors: P0031, P0032, P0051, P0052, P0037, P0038, P0057, P0058 — what to replace and proof it is fixed — symptom, causes and checks

Everyday words: O2 heater code, oxygen sensor heater circuit, P0031, P0051, P0037, P0057, heater circuit low, bank 1 sensor 2 heater.
1. Sensor bad: job sheet Oxygen sensors. All four sensors 50.0 N·m (5.1 kg-m, 37 ft-lb) [EM-22]
2. A sensor that fell more than 0.5 m (19.7 in) on a hard floor is not used any more, also a new one [EC-172]
3. Clean the threads in the exhaust, use the approved anti-seize [EC-172], none on the sensor tip (general advice, not from the manual)
4. Wire bad: repair it, keep it away from the exhaust (general advice, not from the manual)
5. All tests good: wiggle the plug and cable while measuring, sheet Fault that comes and goes [EC-172]
6. All plugs back on, ECM lever locked fully [EC-19], battery on. The ECM was unplugged: relearns in the sheet Relearns
7. Clear the codes
8. Test for the front sensor: start and idle at least 10 seconds, read the codes, also pending ones [EC-165]
9. Test for the rear sensor: warm engine, key OFF 10 seconds, start, 3,500 to 4,000 rpm for 1 minute standing in neutral, idle 1 minute, read the codes [EC-174]
10. The code comes back at once: go back to the wire test, do not buy a second sensor (general advice, not from the manual)
