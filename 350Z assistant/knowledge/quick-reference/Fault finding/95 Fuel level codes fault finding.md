# [EC-490] Fault finding, part 1 of 2: Fuel level sensor codes P0460, P0461, P0462, P0463 — meaning, meter self test without a scan tool — symptom, causes and checks

Everyday words: fuel gauge code, fuel sender code, P0461, P0463, gauge wrong check engine light, fuel gauge stuck.
- P0460: level jumps while the car is parked [EC-490]. P0461: level never changes although you drove far [EC-492]. P0462: signal too low, P0463: too high [EC-494]. Light after two trips [EC-50]
- Safe to drive, but do not trust the gauge: refuel by the trip meter (general advice, not from the manual)
1. U1000, U1001 or U1010 there too: repair that first, sheet Communication codes [EC-490]
2. Gauge self test: key ON, show trip A or trip B, key OFF. Hold the trip meter button, key ON again [DI-15]
3. The trip meter shows 0000.0. Press the button at least 3 times within 7 seconds after key ON [DI-15]
4. All segments and the low fuel light come on. Press and hold the button: every gauge must move to its test position [DI-15]
5. One gauge does not move: the meter is bad, not the tank sensor [DI-15]
6. All move: the fault is a tank sensor, its wires or the meter unit behind the radio area (unified meter and A/C amp.) [EC-491]
- A needle that wanders on hills and in bends, or creeps up slowly when you refuel with the key ON, is normal [DI-20]

# [FL-4] Fault finding, part 2 of 2: Fuel level sensor codes P0460, P0461, P0462, P0463 — sensors and wires, proof — symptom, causes and checks

Everyday words: fuel gauge code, fuel sender code, P0461, P0463, gauge wrong check engine light, fuel gauge stuck.
- Two sensors in series: main on the pump unit (right), sub (left) [FL-4] [DI-21]. Reach them as in the job sheet Fuel pump. No sparks, no smoking
1. Look for torn wires above the tank first [known issues]
2. Main sensor, terminals 2 and 5: empty about 80 Ω, full about 3 Ω. Sub sensor, terminals 1 and 2: empty about 43 Ω, full about 3 Ω [DI-23]
3. Key OFF, plugs off at both sensors and at the meter unit. Continuity: M49 terminal 28 to B28 terminal 1 [DI-20]
4. B28 terminal 2 to B27 terminal 2 [DI-21]
5. B27 terminal 5 to M49 terminal 36 [DI-21]
6. None of these wires may touch ground [DI-20] [DI-21]
7. Wires and sensors good: float arm bent or catching in the tank? No: the meter unit is bad [DI-21]
8. Replace a sensor: job sheet Fuel level sensors
9. Clear the code. P0462, P0463: key ON 5 seconds, read [EC-494]. P0460: idle up to 2 minutes, read [EC-490]
10. P0461: note the gauge, fill in or use up about 30 L (7-7/8 US gal): the needle must move [EC-493]. Do not drain a tank for this test at home (general advice, not from the manual)
