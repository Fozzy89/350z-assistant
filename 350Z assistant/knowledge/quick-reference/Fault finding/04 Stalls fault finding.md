# [BL-151] Fault finding, part 1 of 3: Engine starts then dies, or stalls at idle, when stopping or while driving — starts and dies straight away — symptom, causes and checks

Everyday words: wont stay running after it starts, dies in neutral, starts then dies, dies at idle, stalls when I stop, cuts out while driving, engine shuts off, dies at red lights, stalls when clutch in.
- DIES WHILE DRIVING: 1 push the brake hard ONCE and hold, never pump, the help is used up fast. 2 steer to the side, heavy but it works. 3 hazard lights (general advice, not from the manual)
- Standing in a tunnel or on a fast road: get out on the safe side, behind the barrier, call for help, do not look for the fault there (general advice, not from the manual)
1. Security light steady with the key ON: immobilizer, see the sheet Security light [BL-151]
2. Read the codes first (sheet Read codes). They point at the right part
3. Check that the battery clamps are clean and tight, and that the alternator gives 14.1 - 14.7 V with the engine running [SC-29]. Battery and charging come first for stalling [EC-92]
4. Both rubber intake tubes tight, and both air flow sensors plugged in? Air that sneaks in behind the sensor makes it die [EC-92]
5. Keep it alive with a little throttle: if that works, the idle air is wrong (dirty throttle or lost idle learning), see the sheet Idle wrong
6. It dies whatever you do with the pedal: fuel or spark. Spark test only as in the sheet Cranks but no start: fuel pump fuse out, ALL coils unplugged first [EC-374]. Squeeze the fuel feed hose at key ON: a pulse for 1 second [EC-693]
7. Pump good: fuel pressure at idle should be approx. 350 kPa (3.57 kg/cm², 51 psi) [EC-80]. Low: then job sheet Fuel pump
8. Pump has no power after the engine catches: cam and crank signals or the ECM relay, see the sheet Cam and crank codes

# [EC-569] Fault finding, part 2 of 3: Engine starts then dies, or stalls at idle, when stopping or while driving — stalls at idle or when you come to a stop — symptom, causes and checks

Everyday words: wont stay running after it starts, dies in neutral, starts then dies, dies at idle, stalls when I stop, cuts out while driving, engine shuts off, dies at red lights, stalls when clutch in.
1. Did it start after a dead battery, a battery change or a throttle cleaning? Do the three relearns, see the sheet Idle relearn. Known on 2007 cars [known issues]
2. Take the rubber duct off each throttle body and look for dirt or oil film around the throttle plate [EC-569]. There are two throttle bodies, check both
3. Dirty: clean the inside [EC-569], key OFF, and never force the plate by hand (general advice, not from the manual). Then the relearns
4. PCV valve in the rocker cover: at idle, take it out; it should hiss and pull hard on your finger [EC-45]. No pull: clean or replace hose and valve
5. Listen for a hiss around the hoses, the brake booster hose and the intake plenum: an air leak behind the throttles [EC-92]
6. Stalls when the A/C comes on or when you turn the wheel at a stop: idle learning first, then the power steering pressure switch signal [EC-91]
7. Throttle fault code with the light on: the car may stall every time you stop and restart only in N or P, with no more than 1,000 rpm. That is the stuck-throttle safety mode [EC-89]; see the sheet Throttle codes

# [EC-52] Fault finding, part 3 of 3: Engine starts then dies, or stalls at idle, when stopping or while driving — cuts out while driving — symptom, causes and checks

Everyday words: wont stay running after it starts, dies in neutral, starts then dies, dies at idle, stalls when I stop, cuts out while driving, engine shuts off, dies at red lights, stalls when clutch in.
- Do NOT drive it until the cause is found: steering and brakes get heavy when it dies (general advice, not from the manual)
- No light on? Read the PENDING codes too, a first-time fault is stored there without the light [EC-52]
1. Do all dash lamps go out as it dies? Then it lost all power: battery clamps, main fusible links, ignition switch (general advice, not from the manual)
2. Tachometer drops to zero at once while the car still rolls in gear: suspect the crankshaft sensor signal (general advice, not from the manual). See the sheet Cam and crank codes
3. Only in long hard right-hand corners with a part-full tank: the fuel moves away from the pump pickup [known issues]. Fill the tank and try again
4. Dies hot, restarts after cooling down: test fuel pressure and spark while it is dead. A sensor that fails hot is the other suspect (general advice, not from the manual)
5. Fuel level low? The gauge can read wrong (P0461) [known issues]. Running dry can make it misfire and damage the catalysts [GI-5]
6. Wiggle test: engine idling, gently move the wires at the sensors, coils and the engine bay module. If it stumbles you found the bad plug [GI-24]
7. Grounds: loosen, clean and tighten E17, E43 and B102, or F152 on cars without VDC, navigation and phone [EC-146]
8. ECM relay power: engine bay module, meter from terminal 17 to ground with key ON: battery voltage [EC-147]
