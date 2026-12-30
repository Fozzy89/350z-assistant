# [EC-218] Fault finding, part 1 of 2: Intake air temperature sensor codes P0112, P0113, P0127 — meaning, safe to drive, checks first — symptom, causes and checks

Everyday words: IAT sensor code, intake air temp, P0113, P0112, P0127, air temperature sensor.
- The sensor is built into the air flow sensor of the right side (bank 1). The one in the left sensor is not used for engine control [EC-218]
- P0112: signal too low. P0113: signal too high, for example unplugged or a broken wire [EC-218]. P0127: shows much hotter than the engine temperature fits [EC-243]
- Check engine light after two trips [EC-48] [EC-49]. Safe to drive (general advice, not from the manual)
- P0102 there too: the engine is held to 2,400 rpm [EC-208], only a short way home, no highway (general advice, not from the manual)
1. P0102 there too, or it came after air filter work: the plug of the right air flow sensor is off or not clicked in (general advice, not from the manual)
2. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-220]
3. Key OFF, unplug the right air flow sensor. Measure in the sensor, terminals 5 and 6: 1.800 - 2.200 kilo-ohms at 25°C (77°F) [EC-222]. Colder air gives more, hotter gives less
4. Wrong: replace the right air flow sensor, the sensor is part of it [EC-222]. Bolt 1.5 N·m (0.15 kg-m, 13 in-lb), inch-pounds [EM-15]

# [EC-221] Fault finding, part 2 of 2: Intake air temperature sensor codes P0112, P0113, P0127 — wire tests, repair, proof — symptom, causes and checks

Everyday words: IAT sensor code, intake air temp, P0113, P0112, P0127, air temperature sensor.
5. Sensor good: key ON, car side plug, meter from terminal 5 to ground: about 5V [EC-221]. No 5V: repair the wire to the engine computer (ECM) 67 (W/L, white with blue) [EC-221] [EC-110]
6. Key OFF, battery minus off, ECM plug off [EC-19]. Terminal 6 to ECM 68 (B, black): continuity, no contact to power or ground [EC-221] [EC-111]
7. P0127 and the sensor is good: wiggle plug and wire, sheet Fault that comes and goes [EC-245]. Hot air sucked in by an open intake behind the radiator also reads hot (general advice, not from the manual)
8. Plugs on, battery on, clear the code. Key ON 5 seconds, read again, also pending codes: P0112 and P0113 show at once [EC-218]
9. P0127: start with the engine not fully hot, drive over 70 km/h (43 MPH) for 100 seconds, read again [EC-244]
