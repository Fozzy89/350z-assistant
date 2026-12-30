# [EC-324] Fault finding, part 1 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — P0171 and P0174, too lean — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
- P0171 is bank 1, the car's right side (cylinders 1, 3, 5); P0174 is bank 2, the left side [EC-324] [EC-96]. Too much air or too little fuel. The check engine light comes on after two trips [EC-324]
- Air filter, plenum or other intake work shortly before the code: that is the first suspect, not a coincidence. Look at every clamp, hose and both air flow sensor plugs first (general advice, not from the manual)
- Safe to drive gently if it runs smoothly and does not ping (general advice, not from the manual)
- BOTH codes: think of what both sides share, fuel pressure or a plenum leak. ONLY ONE code: what only that side has, its air tube, air flow sensor, exhaust leak, injectors, A/F sensor; not fuel pressure (general advice, not from the manual)

# [EC-324] Fault finding, part 2 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — P0171 and P0174, tests in order — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
1. Fuel in the tank? Lack of fuel is on the manual's list [EC-324]
2. Exhaust leak before the catalyst: listen at idle, a ticking hiss [EC-330]
3. Air leak after the air flow sensor: listen along the air tubes, throttle bodies, plenum; check the PCV hose [EC-330]
4. After intake work: check clamps and hoses first (general advice, not from the manual)
5. RELEASE the pressure before the gauge goes in [EC-79]. Fuel pressure at idle: about 350 kPa (3.57 kg/cm², 51 psi) [EC-331]. Low: pump, regulator, lines, clogged filter [EC-332]
6. Air flow sensors on a scan tool, warm: 2.0 - 6.0 g·m/sec at idle, 7.0 - 20.0 at 2,500 rpm [EC-332]. Off: plug, then clean the sensor, job sheet MAF sensors and throttle bodies
7. Injectors: each one must click at idle [EC-332]. Clogged one: job sheet Fuel injectors
8. Exhaust sensor (A/F sensor 1) of that side and its wiring [EC-331]. Swap test left for right: next part
9. Found something, also only one loose hose: fix it, clear ALL codes, drive, read again. Only what comes back counts. Both sides share one plenum, so one leak can set both codes (general advice, not from the manual)

# [EM-22] Fault finding, part 3 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — swap the A/F sensors (upstream O2 sensors) left and right, P0174 or P0171: which sensor is bad — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
1. Only after the leak search. Exhaust fully cold [EM-22]. Mark each sensor with the side it CAME from
2. Screw in by hand, then 50.0 N·m (5.1 kg-m, 37 ft-lb), too tight damages it [EM-22] [EM-25]. A dropped sensor is trash [EC-256]
3. Clear the codes, drive, read again
- P0174 (left) turns into P0171 (right): the bad sensor now sits on the RIGHT, it is the one that CAME FROM THE LEFT. Replace that one, the other is good
- P0171 (right) turns into P0174 (left): the bad sensor now sits on the LEFT, it is the one that CAME FROM THE RIGHT
- Same code as before: not the sensor. Look for a leak, wiring or fuel on that side (general advice, not from the manual)

# [EC-334] Fault finding, part 4 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — P0172 and P0175, too rich — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
- P0172 is bank 1 (right side), P0175 bank 2 (left side): too much fuel. Light on after two trips [EC-334]
- Strong fuel smell, black smoke or fuel in the oil: stop driving, raw fuel ruins the catalysts and thins the oil (general advice, not from the manual)
1. Smell the dipstick, look at the plugs: black and sooty means rich (general advice, not from the manual)
2. Exhaust leak before the catalyst, then an air leak after the air flow sensor: listen at idle [EC-340]
3. Fuel pressure at idle must be about 350 kPa (3.57 kg/cm², 51 psi) [EC-80]. Too high: fuel pressure regulator, job sheet Fuel pressure
4. Air flow sensors, warm: 2.0 - 6.0 g·m/sec at idle, 7.0 - 20.0 at 2,500 rpm [EC-332]
5. Injectors: each must click [EC-332], and none may drip. Drip test with the rail out and key ON is a fire risk: job sheet Fuel injectors [EC-410]
6. Exhaust sensor (A/F sensor 1) and its wiring [EC-341]
7. Clogged air filter: look at both (general advice, not from the manual)
8. Rich only after a cold start and poor heat: coolant temperature sensor, 2.37 - 2.63 kilo-ohms at 20 °C (68 °F), 0.236 - 0.260 at 90 °C (194 °F) [EC-247]

# [EC-247] Fault finding, part 5 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — raw fuel in the engine oil, dipstick smells of gas, level rising — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
- FUEL IN THE OIL: do NOT run the engine, thin oil ruins the bearings (general advice, not from the manual)
1. First only tests with the engine OFF: read the codes, look at the plugs (black, wet), measure the coolant temperature sensor: 2.37 - 2.63 kilo-ohms at 20 °C (68 °F) [EC-247]
- A dripping injector or too high fuel pressure gives a RICH code (P0172, P0175), never a lean one (general advice, not from the manual)
2. Look for an injector that drips: job sheet Fuel injectors [EC-410]
3. Cause repaired: oil and filter new BEFORE the first start (general advice, not from the manual)
4. Only then the tests with the engine running: fuel pressure about 350 kPa (51 psi) at idle [EC-80], injectors must click [EC-332]

# [EC-334] Fault finding, part 6 of 6: Codes P0171 and P0174 too lean, P0172 and P0175 too rich — flooded, too rich to start — symptom, causes and checks

Everyday words: P0171, P0174, system too lean, lean code, running lean, vacuum leak, P0172, P0175, running rich, too rich.
1. Will not start now: it may be flooded. Crank with the accelerator pressed down; no start, then take the plugs out and look for fouling [EC-334]
