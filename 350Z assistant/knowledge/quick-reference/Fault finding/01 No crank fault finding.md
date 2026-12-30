# [SC-8] Fault finding, part 1 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — what the sound tells you and the first checks — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
- DANGER, clunk or stop after deep water, a big puddle, or coolant loss: a cylinder may be full of water. Do NOT try the starter again, sheet Drove through deep water (general advice, not from the manual)
- Engine spins but does not fire: sheet Cranks but no start.
1. Turn the key to ON and look at the dash. No lamps at all: flat battery, dirty battery terminals or a melted main fusible link. Go to the battery checks first (general advice, not from the manual)
2. Fast clicking with dim lamps: weak battery or poor battery connections (general advice, not from the manual)
3. One solid click with bright lamps: look at the starter's own power wire, ground and the starter (general advice, not from the manual)
4. Silence with bright lamps: the starter is not getting its signal. Check the pedal or selector first, then the fuses
5. Automatic: selector firmly in P, then try N. Only P or N works [SC-9]
6. Automatic: starts in N but not in P, or only when you wiggle the lever: the park/neutral signal is the suspect, not the starter [SC-9]
7. Twist both battery clamps by hand. Loose or crusty: clean and tighten, terminal nut 5.4 N·m (0.55 kg-m, 48 in-lb), inch-pounds [SC-7]
8. Red security (key) light steady with the key ON: the key was not accepted [BL-151]. Only this key on the ring, no other chips; try the other key [known issues]. Sheet Security light

# [general advice] Fault finding, part 2 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — the key will not turn in the ignition — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
1. The steering lock holds it. Turn the steering wheel left and right while you turn the key gently (owner's manual)
2. Try the other key. Never force it, never spray thick oil in: a little graphite or dry lubricant (general advice, not from the manual)
3. Still stuck: worn key or lock cylinder, locksmith or dealer (general advice, not from the manual). The manual has no page for the lock cylinder alone, sheet Light, wiper, hazard and ignition switch

# [SC-14] Fault finding, part 3 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — battery and voltage tests with a meter — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
- Set the meter to DC volts.
1. BEFORE cranking for tests, take out the fuel pump fuse and crank until the fuel pressure is gone, so the engine cannot start. The fuse stays OUT until ALL tests here are done. Clutch pedal down, or automatic in P or N [SC-14]
2. Fuel pump fuse out? If not, step 1 first. Then meter on the battery posts while someone holds the key at START, not at rest. Weak when it drops below 9.9 V at 1°C (34°F) or warmer; −9 to 0°C (16 to 32°F): 9.5 V; colder: 9.1, then 8.6 V [SC-16]
3. Below the limit: charge the battery slowly, never quick charge a flat battery, and test again [SC-6]. Still low: then job sheet Battery

# [SC-14] Fault finding, part 4 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — starter clicks or stays silent: voltage drop test at the starter, small wire, is it the starter — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
- DANGER, clunk or stop after deep water, a big puddle, or coolant loss: a cylinder may be full of water. Do NOT try the starter again, sheet Drove through deep water (general advice, not from the manual)
- BEFORE step 4: fuel pump fuse OUT so the engine cannot start, clutch pedal down or automatic in P or N [SC-14]. Battery first (part before), a weak one looks like a bad cable [SC-14]
4. Meter from the starter B terminal (thick wire) to ground. Should be battery voltage [SC-14]
5. Meter from battery plus to the starter B terminal while cranking: bad when 0.5 V or more, it should be less than 0.5 V. Too much: clean or replace the plus cable connections [SC-14]
6. Meter from the starter case to battery minus while cranking: bad when 0.2 V or more, it should be less than 0.2 V. Too much: clean the engine ground [SC-15]
7. Unplug the starter's small connector F44. Meter from terminal 1 to ground, clutch pedal down or P/N, key at START: battery voltage [SC-15]
8. All of these tests good and still no crank: YES, it IS the starter, no more tests, take it out [SC-15]: job sheet Starter
9. No voltage at F44: the starter is not the problem, go to the starter signal part [SC-15]

# [PG-23] Fault finding, part 5 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — no signal to the starter (fuses, clutch switch, selector switch, relay) — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
1. Fuses in the engine bay fuse and relay module (IPDM E/R): No. 71 (10A), No. 78 (15A) and, manual gearbox, No. 89 (10A), which feeds the clutch switch [PG-23] [SC-8]
2. Fusible link M (40A) feeds the ignition switch [SC-8]; it sits in the engine bay fusible link box [PG-86]
3. A blown fuse has a reason: find the short before fitting a new one, and never fit a bigger one [PG-15]
4. Manual, clutch switch test: unplug the clutch interlock switch at the pedal and check continuity between terminals 1 and 2. Pedal pressed: continuity. Pedal released: none [SC-8]
5. Manual, switch good but too far away: with the pedal fully pressed the gap C at the switch should be 0.1 - 1.0 mm (0.004 - 0.039 in) [CL-5]; then switch lock nut 13.3 N·m (1.4 kg-m, 10 ft-lb) [CL-6]
6. Automatic: the gearbox computer (TCM) sends the P/N signal to the module on its terminal 9 [SC-9]. Read the gearbox codes too: P0615 is the start signal circuit code [AT-99]
7. Fuses and switch good, still no signal: check the ignition switch, then the starter relay and its wiring [SC-15]
8. The starter relay is inside the module and cannot be removed or swapped on its own [PG-16]; a dead relay means the whole module

# [SC-15] Fault finding, part 6 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — starter stays engaged, keeps cranking after the key is released — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
- DANGER: battery negative cable OFF at once. Hands away from the starter and belts while it can crank (general advice, not from the manual)
1. Key springs back from START by itself? A stuck ignition switch or lock keeps the signal on: sheet Light, wiper, hazard and ignition switch
2. Battery off: unplug the small connector F44 at the starter [SC-15]. Nobody under the car, lever in P. Battery back on, key OFF
3. It cranks with F44 unplugged: the starter itself (magnetic switch welded): new starter (general advice, not from the manual)
4. It does not crank: the signal is stuck on. Key out of START, meter from terminal 1 of the F44 plug to ground: battery voltage belongs there only at START [SC-15]. Voltage now: ignition switch, then the starter relay inside the IPDM E/R [SC-15]
5. After long cranking: starter and cable cold before the next try, look at the ring gear teeth (general advice, not from the manual)

# [SC-14] Fault finding, part 7 of 7: Engine does not turn over: silence, one click or fast clicking when you turn the key (starting system) — after it cranks again, and how to get home — symptom, causes and checks

Everyday words: car wont start, just clicks, nothing happens when I turn the key, dead, no crank, rapid clicking, single click, key wont turn in the ignition, starter relay test, starter wont turn, starter stays on, starter keeps cranking, P0615.
1. Fuel pump fuse back in after testing, or it will crank and never start [SC-14]
2. Alternator check with the engine running: regulated voltage 14.1 - 14.7 V [SC-29]. Lower: the battery went flat because it is not being charged, use the sheet Battery light
3. Battery flat again after standing: use the sheet Battery drain
4. Jump starting: 12-volt booster only [SC-4]; order of cables is in the sheet Jump start problems
5. Manual or automatic: the owner's manual says do NOT push start or tow start this car. Raw fuel can destroy the catalysts, and an automatic cannot be push started at all (owner's manual, In case of emergency)
6. Do not hold the key at START for more than fifteen seconds at a time, then key OFF and wait ten seconds before you try again (owner's manual)
7. Starter spins with a whirring noise but the engine does not turn: the starter is not engaging. Take the starter out and look at its pinion gear and at the flywheel teeth (general advice, not from the manual); then job sheet Starter
