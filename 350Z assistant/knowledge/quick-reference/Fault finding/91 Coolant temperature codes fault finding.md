# [EC-223] Fault finding, part 1 of 2: Engine coolant temperature sensor codes P0117, P0118, P0125 — meaning, safe to drive, easy checks — symptom, causes and checks

Everyday words: coolant temp sensor code, ECT code, P0118, P0117, P0125, radiator fans run all the time, hard start when cold.
- P0117: signal too low. P0118: signal too high, for example unplugged or a broken wire. Light on at once [EC-223] [EC-48]
- P0125: even long after the start the engine is not warm enough: sensor, wire or thermostat. Light after two trips [EC-239] [EC-49]
- With P0117 or P0118 the computer invents a temperature: 40°C (104°F) at the start, 80°C (176°F) after about 4 minutes. The radiator fans run whenever the engine runs, that is wanted [EC-223]
- Drive only to the repair and watch the gauge; gauge rising to hot: stop, sheet Overheating (general advice, not from the manual)
1. P0125 together with P0117 or P0118: repair P0117 or P0118 first [EC-239]
2. Only P0125: coolant level, engine cold. Then hold the lower radiator hose while the cold engine warms up: no warm coolant may flow while the engine is under 70°C (158°F) [EC-242]. It gets warm at once: thermostat stuck open, job sheet Thermostat and coolant. Keep hands off belt and fans
3. Key OFF, look at the sensor plug at the rear of the engine, between the cylinder heads [CO-28]: loose, green, coolant inside?
4. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-226]
- P0128 (runs too cold) is in the sheet Runs too cold

# [EC-228] Fault finding, part 2 of 2: Engine coolant temperature sensor codes P0117, P0118, P0125 — tests with a multimeter, repair, proof — symptom, causes and checks

Everyday words: coolant temp sensor code, ECT code, P0118, P0117, P0125, radiator fans run all the time, hard start when cold.
1. Key OFF, sensor unplugged. Resistance between its two pins: 2.37 - 2.63 kilo-ohms at 20 °C (68 °F), 0.68 - 1.00 at 50 °C (122 °F), 0.236 - 0.260 at 90 °C (194 °F) [EC-228]. Wrong: replace it, job sheet Coolant temperature sensor
2. Sensor still UNPLUGGED, key ON, car side plug, meter from terminal 1 to ground: about 5V [EC-227]. None: repair the wire to the engine computer (ECM) 71 (Y/B, yellow with black) [EC-227] [EC-111]
3. Key OFF, battery minus off, ECM plug off [EC-19]. Terminal 2 to ECM 84 (G, green): continuity, no contact to ground or power [EC-227] [EC-112]
4. ECM 84 is shared with the oil temperature sensor and the rear oxygen sensors [EC-112]: codes from several of them point to this wire (general advice, not from the manual)
5. Scan tool, engine cold in the morning: coolant and intake air temperature nearly the same (general advice, not from the manual)
6. Never pull it just to look. New sensor, engine COLD: new washer, 24.5 N·m (2.5 kg-m, 18 ft-lb) [CO-28]. Coolant topped up and bled
7. Plugs on, ECM lever locked [EC-19], battery on, sheet Relearns
8. Clear the code. Key ON, wait 5 seconds, read again: P0117 and P0118 come back at once if not fixed [EC-224].
9. P0125: two normal cold starts with a proper warm-up, read again, also pending codes (general advice, not from the manual)
