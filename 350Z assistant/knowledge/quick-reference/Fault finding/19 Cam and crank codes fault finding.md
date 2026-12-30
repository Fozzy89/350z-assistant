# [EC-386] Fault finding, part 1 of 4: Camshaft and crankshaft sensor codes P0335, P0340, P0345, P1078, P1084 — what they mean and is it safe — symptom, causes and checks

Everyday words: P0335, P0340, P0345, P1078, P1084, cam sensor, crank sensor, camshaft position sensor, stalls when hot.
- Driving: P0335, or it has already died while driving: do NOT drive it until fixed. Only a cam sensor code and it runs well: short careful trips, no highway, until fixed (general advice, not from the manual)
- P0335: crankshaft sensor, on the oil pan at the rear of the engine, by the gearbox [EC-386]. It is reached from below and held by one bolt, the oil pan stays on [EC-393]. Engine can stall any time or not start (general advice, not from the manual)
- P0340: camshaft sensor bank 1 (right side), P0345: bank 2 (left side) [EC-50] [EC-395]
- P1078: exhaust cam sensor bank 1, P1084: bank 2 [EC-51]
- Light comes on after two trips for all of them [EC-50] [EC-51]
1. Battery and starter first: a weak battery or slow cranking alone can set P0340 or P0345 [EC-395]. Charging, engine running: 14.1 - 14.7 V [SC-29]
2. P0643 also there: fix that first [EC-394]
3. P0340 or P0345 together with P0011 or P0021: check the oil pressure first, sheet VVT codes
4. Owners changed cam sensors without curing P0345: test before you buy [known issues]. Sensors swapped left to right: only a code that MOVES to the other bank proves the sensor (general advice, not from the manual)
5. Codes after engine work: plug on the right sensor, connector clicked, wire not trapped (general advice, not from the manual)

# [EC-390] Fault finding, part 2 of 4: Camshaft and crankshaft sensor codes P0335, P0340, P0345, P1078, P1084 — tests before buying a sensor — symptom, causes and checks

Everyday words: P0335, P0340, P0345, P1078, P1084, cam sensor, crank sensor, camshaft position sensor, stalls when hot.
1. Grounds: loosen and retighten E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-390]
- Which sensor: each rocker cover has two, side by side. The cam sensor (PHASE) is the inner one, toward the middle of the engine; the outer one, toward the fender, is the exhaust cam sensor. Picture on [EC-402]
2. Unplug the sensor and look: oil in the plug, green or bent pins? (general advice, not from the manual)
3. Key ON, sensor unplugged, MEASURE with a meter from plug terminal 1 to ground, never connect them: about 5V. Crank sensor [EC-391], cam sensors [EC-402]
4. ONLY if no 5V there, with all other plugs still in. P0340, bank 1: only the exhaust cam sensor bank 1 and the power steering pressure sensor share its supply [EC-398]; unplug those two one by one: 5V comes back, that one is shorted. If not, check the wire (R/L) to ECM terminal 60 [EC-398]
- P0335, no 5V: FIRST key OFF, engine computer unplugged, wire from sensor terminal 1 to ECM terminal 46 must have continuity; open: repair it [EC-391]
- Then, and for P0345: the supply is shared with pedal sensor 2, fuel tank pressure sensor, A/C pressure sensor and exhaust cam sensor bank 2. One short kills them all: unplug one after the other until the 5V comes back [EC-391]
- Five volts there: do NOT buy a sensor yet. The other two wires come first, next part

# [EC-391] Fault finding, part 3 of 4: Camshaft and crankshaft sensor codes P0335, P0340, P0345, P1078, P1084 — 5V is good: the other two wires, the sensor itself and the signal plates — symptom, causes and checks

Everyday words: P0335, P0340, P0345, P1078, P1084, cam sensor, crank sensor, camshaft position sensor, stalls when hot.
- Code still there after a NEW sensor? ASK HIM FIRST, before any wire: did you clear the code? Is it the INNER sensor, on the right side for P0340 (left for P0345)? Is the part number right, genuine?
- Come here only after 5V was measured: sensor unplugged, key ON, plug terminal 1 to ground, about 5V [EC-391] [EC-402]. No 5V: part before this
- Wires, key OFF, sensor and engine computer (ECM) unplugged, each must connect through:
- Crank sensor: terminal 2 to ECM 47, terminal 3 to ECM 37 [EC-392]
- Cam sensor, ground wire: terminal 2 to ECM 96 (bank 1) or 92 (bank 2) [EC-403]
- Cam sensor, signal wire: terminal 3 to ECM 59 (bank 1) or 63 (bank 2) [EC-397] [EC-404]. It is 3, not 2: EC-404 prints 2 by mistake, the wiring diagram shows 3 [EC-397]

# [EC-391] Fault finding, part 4 of 4: Camshaft and crankshaft sensor codes P0335, P0340, P0345, P1078, P1084 — wires are good: sensor out, signal plates, new sensor and torque — symptom, causes and checks

Everyday words: P0335, P0340, P0345, P1078, P1084, cam sensor, crank sensor, camshaft position sensor, stalls when hot.
- Code still there after a NEW sensor: before anything below, ASK HIM if the code was cleared, if it is the right side and the inner sensor, and if the part is genuine (general advice, not from the manual)
- Only after 5V at plug terminal 1 (key ON, sensor unplugged) [EC-391] and good wires, parts 2 and 3
5. Sensor out (crank sensor: the oil pan stays on), look for chips and metal dirt on the tip [EC-393]
6. Resistance between each pair of the three pins: must not be 0 and not open (∞), at 25°C (77°F) [EC-393]. A good reading does not clear a sensor that fails only hot
7. Look through the hole: chipped teeth on the crank signal plate [EC-393], dirt or chips on the signal plate at the back of the camshaft [EC-404]
8. Fit a genuine sensor, new O-ring where it has one. Bolt: cam sensors [EM-40] and crank sensor [EM-107] 7.0 N·m (0.71 kg-m, 62 in-lb), inch-pounds. Job sheet Camshaft and crankshaft sensors. Clear the code
9. Chain or cam work was done just before: check the chain marks, sheet VVT codes
