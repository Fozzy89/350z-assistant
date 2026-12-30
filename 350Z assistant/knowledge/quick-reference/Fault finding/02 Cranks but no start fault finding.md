# [EC-90] Fault finding, part 1 of 5: Engine turns over but will not start: security light, fuel, spark and sensors — first checks without tools — symptom, causes and checks

Everyday words: cranks but wont fire, turns over but wont start, no spark, no fuel, engine spins not catching, wont fire up.
- Order: security light, codes, fuel, spark, sensors, then compression. The manual puts fuel pump, injectors, electric throttle and ignition first, then the computer's power and ground [EC-90]
1. Fuel in the tank? The gauge can be wrong. If in doubt, add some fuel (general advice, not from the manual)
2. Watch the security light with the key ON. Normal: it goes out. Steady ON: the immobilizer blocks the engine, see the sheet Security light [BL-151]
3. Watch the check engine light with the key ON, engine off: it must be lit [EC-64]. Dark: check the ECM power fuses, see the power part of this sheet
4. Listen near the rear of the car as the key goes to ON: the fuel pump should hum for 1 second [EC-691]. No hum: do the fuel part
5. Read the codes before unplugging anything, see the sheet Read codes. P0335, P0340 or P0345: sheet Cam and crank codes
6. Does it crank slowly? A weak battery or starter alone can cause no-start and even cam sensor codes [EC-395]; use the sheet No crank, battery tests
7. Strong fuel smell or wet plugs: the engine may be flooded. Hold the accelerator to the floor and crank [EC-334]
8. Will not start right after a job? Fuel lines were open: is the 15A fuel pump fuse No. 81 back in [PG-23]? Then every connector, hose and fuse touched in that job. The first start after fuel work takes longer (general advice, not from the manual)

# [EM-89] Fault finding, part 2 of 5: Engine turns over but will not start: security light, fuel, spark and sensors — engine died while driving, now it cranks faster than normal — symptom, causes and checks

Everyday words: cranks but wont fire, turns over but wont start, no spark, no fuel, engine spins not catching, wont fire up.
- Stop cranking. Faster and lighter than normal, no rhythm of compression: chain or sprocket trouble, or no compression (general advice, not from the manual). A new battery does not explain it
1. Oil cap off, look in, helper turns the crank clockwise by hand: the camshaft must turn with it (general advice, not from the manual). It does not, or it stops hard: do not turn further, sheet Timing chain slipped
2. Compression test: at least 981 kPa (10.0 kg/cm², 142 psi) [EM-89]. Low on all: valve timing, job sheet Timing chain (general advice, not from the manual)
3. Only when the camshafts turn and compression is good: spark, fuel, crank sensor, the parts below

# [FL-3] Fault finding, part 3 of 5: Engine turns over but will not start: security light, fuel, spark and sensors — fuel: pump, pressure and injectors — symptom, causes and checks

Everyday words: cranks but wont fire, turns over but wont start, no spark, no fuel, engine spins not catching, wont fire up.
- No flames or sparks, fire extinguisher ready [FL-3]
- Pump tests need the fuel pump fuse IN [EC-693]
1. Pinch the rubber fuel feed hose at the engine and have someone turn the key ON: a pulse for 1 second [EC-693]
2. Pulse felt: the pump runs
3. No pulse: fuel pump fuse No. 81 (15A) in the engine bay fuse module (IPDM E/R) [PG-23]
4. Fuse good: measure pump power (plug: under the luggage floor behind the seats [FL-4]). Unplug the condenser in the pump wiring: its terminal 1 should show battery voltage for 1 second after key ON [EC-694]. Terminal 1 of the pump plug should then have it too, terminal 3 is ground [EC-696]
5. Voltage there but no pump: measure the pump, terminals 1 and 3: 0.2 - 5.0Ω at 25°C (77°F) [EC-697]. Outside that: then job sheet Fuel pump
6. No voltage there: wiring, the fuel pump relay inside the module, or the ECM. The relay cannot be swapped on its own [PG-16]
7. Fuel pressure with a gauge: approx. 350 kPa (3.57 kg/cm², 51 psi) [EC-80]. Release the pressure first, and use new O-rings and clamps [FL-3]
8. Pressure low: look for a kinked or blocked fuel hose, then replace the fuel filter and pump assembly in the tank [EC-80], job sheet Fuel pump
9. Injectors: each should make a clicking sound at idle [EC-373]; listen with a rod while cranking. All six silent: check the 10A fuse in the inside fuse block and battery voltage at injector terminal 1 with the key ON [EC-689]

# [EC-374] Fault finding, part 4 of 5: Engine turns over but will not start: security light, fuel, spark and sensors — spark: how to test it safely — symptom, causes and checks

Everyday words: cranks but wont fire, turns over but wont start, no spark, no fuel, engine spins not catching, wont fire up.
- WARNING: high voltage. Follow the order exactly, or stray sparks meet fuel vapor or kill a coil
1. Fuel pump fuse out, start or crank until the fuel pressure is gone [EC-374]
2. Unplug ALL six ignition coils, so nothing else sparks [EC-374]
3. Take out the coil and plug of the cylinder you test, and crank for 5 seconds or more to blow fuel out of the cylinder [EC-374]
4. Plug into the coil, CONNECTOR BACK ON THIS ONE COIL, and tie it so the plug tip sits 13 - 17 mm from bare engine metal [EC-374]
5. More than 17 mm can damage the coil; less than 13 mm can show a spark even with a bad coil [EC-374]
6. Stay 50cm away and crank for about 3 seconds. Good: a spark jumps every time [EC-374]
7. Spark on that cylinder: test the others the same way. All good: spark is not the problem
8. No spark: repeat with a known-good plug. Spark now: the old PLUG is bad, not coil or wiring. Still none: that coil or its wiring [EC-374]. Try a coil that sparked; if that one works there, the first coil is bad, then job sheet Spark plugs
9. No spark on all six: SECURITY LIGHT first, key ON. Steady light: the immobilizer blocks it [BL-151], see the stage before. Then coil power. Meter from coil terminal 3 to ground with key ON: battery voltage [EC-707]. Then fuse No. 77 (15A), which feeds the ECM relay [EC-699]
10. Coil power good but no spark anywhere: crankshaft sensor or cam sensor signal, see the sheet Cam and crank codes
11. After the test: plugs and coils back in, all six coils plugged in, fuel pump fuse back in [EC-80]

# [PG-23] Fault finding, part 5 of 5: Engine turns over but will not start: security light, fuel, spark and sensors — engine computer power, sensors and engine condition — symptom, causes and checks

Everyday words: cranks but wont fire, turns over but wont start, no spark, no fuel, engine spins not catching, wont fire up.
1. ECM power: fuse No. 77 (15A) in the engine bay module [PG-23]
2. Engine bay module, meter from terminal 17 to ground, key ON: battery voltage. Missing: relay or module [EC-147]
3. Engine grounds: loosen, clean and tighten the ground bolts E17, E43 and B102, or F152 on cars without VDC, navigation and phone [EC-146]
4. One shorted sensor can pull down the supply shared by several sensors. P0643 together with other codes: fix P0643 first [EC-394]
5. Unplugged air flow sensors: refit them, there are two on this engine, one per intake side [EC-197]
6. Spark and fuel are there but no start: compression. Minimum 981 kPa (10.0 kg/cm², 142 psi) at 300 rpm; a good engine has 1,275 kPa (13.0 kg/cm², 185 psi) [EM-89]
7. Low on all cylinders after chain work, or after a bang and rattle: valve timing may be off. Do not keep cranking (general advice, not from the manual); then job sheet Timing chain
8. Spins very fast and light with no compression sound: same suspicion, chain or sprocket. Stop cranking (general advice, not from the manual)
9. Exhaust blocked (dented pipe or melted catalyst) can also stop it running: look for dents, and hear whether air comes out of both tailpipes while cranking (general advice, not from the manual)
