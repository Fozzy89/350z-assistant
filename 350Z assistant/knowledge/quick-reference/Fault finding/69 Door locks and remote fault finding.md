# [BL-75] Fault finding, part 1 of 5: Power door locks or the remote (key fob) do not work, step by step — first sort out which part fails — symptom, causes and checks

Everyday words: doors wont lock, remote not working, key fob dead, one door wont unlock, door wont open from inside, inside handle, lock clicks but door does not open, clicker.
- Safe to drive, but check that you can open both doors from inside before you go (general advice, not from the manual)
1. Remote dead, lock button in the door works: remote side, go to the remote block [BL-75]
2. Button dead, remote works: door button or its wire [BL-42]
3. Only one door does not move: lock motor (actuator) of that door, or its wires [BL-45] [BL-46]
4. Nothing works, and the windows are dead too: shared power or the data line between the window switches and the body computer (BCM). See the sheet Power window faults [BL-36]
5. Fuses for the locks: 40A fusible link F and 10A No. 18 feed the body computer, 10A No. 21 feeds the key switch [BL-23]
6. Doors lock and unlock again by themselves: normal when you press lock with the key in the ignition and the doors open, it stops you locking the key in [BL-24]
7. Key in the driver door: one turn to unlock opens only the driver door. A second turn within 5 seconds opens the passenger door too [BL-24]

# [BL-98] Fault finding, part 2 of 5: Power door locks or the remote (key fob) do not work, step by step — door unlocks but does not open from inside or outside — symptom, causes and checks

Everyday words: doors wont lock, remote not working, key fob dead, one door wont unlock, door wont open from inside, inside handle, lock clicks but door does not open, clicker.
1. Opens only from OUTSIDE: inside handle cable is off or broken. It hooks on behind the door panel, next to the lock knob cable [BL-98]
- Nobody rides next to a door that does not open from inside (general advice, not from the manual)
2. Opens only from INSIDE: outside handle rod. Its bushing needs 0.5 - 2.4 mm (0.020 - 0.094 in) clearance [BL-98]
3. Neither: knob really up? Then the lock itself or both cables (general advice, not from the manual)
4. Door panel off: see the sheet Door panel. Lock and handles: sheet Door lock and handles. New TORX bolts for the lock [BL-98]
- Until it is fixed, that person cannot get out alone after a crash: do not carry passengers there (general advice, not from the manual)

# [BL-45] Fault finding, part 3 of 5: Power door locks or the remote (key fob) do not work, step by step — one door does not lock or unlock (needs a multimeter) — symptom, causes and checks

Everyday words: doors wont lock, remote not working, key fob dead, one door wont unlock, door wont open from inside, inside handle, lock clicks but door does not open, clicker.
1. Listen at the door while a helper presses the lock button. It buzzes but the knob does not follow: worn actuator or a rod came off (general advice, not from the manual)
2. DRIVER door only: at the body computer plug M91, terminal 50 pulses to battery voltage on lock, terminal 44 on unlock [BL-45]
3. PASSENGER door only: plug M91, terminal 50 pulses on lock, terminal 51 on unlock [BL-46]
4. No pulse at the body computer: the body computer is at fault [BL-45] [BL-46]
5. Pulse is there: check the wires to the door. Driver door plug D11: lock wire to terminal 1, unlock wire to terminal 3 [BL-45]. Passenger door plug D40: lock wire to terminal 1, unlock wire to terminal 3 [BL-46]
6. Wires good: replace the actuator, see the sheet Door lock and handles [BL-45]
7. Wires often break in the rubber boot between body and door: look there first (general advice, not from the manual)

# [BL-75] Fault finding, part 4 of 5: Power door locks or the remote (key fob) do not work, step by step — the remote does not work — symptom, causes and checks

Everyday words: doors wont lock, remote not working, key fob dead, one door wont unlock, door wont open from inside, inside handle, lock clicks but door does not open, clicker.
1. Take the key out of the ignition. With the key in, panic, hatch or trunk release and window opening are off on purpose [BL-75]
2. Try the second remote. If that one works, the first remote is at fault (general advice, not from the manual)
3. Battery of the remote: 2.5 - 3.0 V is good [BL-77]
4. Change it: open the lid with a coin, new battery with the negative side as the picture shows, do not touch the circuit board. Then press the button two or three times [BL-91]
5. Battery good: register the remote again AT HOME with the key, NO scan tool needed, next block [BL-90]
6. Still dead with all remotes: receiver, then body computer [BL-75]
7. No horn chirp or flash when locking: a door may still count as open. The answer signal is off while any door switch says open [BL-62]
8. Chirp only gone: it may be switched off. Hold LOCK and UNLOCK together for more than 2 seconds to change between chirp and silent [BL-62]
9. Doors lock by themselves after you unlock with the remote: normal if no door is opened within 1 minute [BL-62]

# [BL-90] Fault finding, part 5 of 5: Power door locks or the remote (key fob) do not work, step by step — register a remote without a scan tool — symptom, causes and checks

Everyday words: doors wont lock, remote not working, key fob dead, one door wont unlock, door wont open from inside, inside handle, lock clicks but door does not open, clicker.
- Have ALL remotes with you, and close all doors [BL-90]
1. Put the key in the ignition lock and pull it fully out, more than six times within 10 seconds. The hazard lights flash twice. Too fast does not work [BL-90]
2. Put the key in and turn it to ACC [BL-90]
3. Press any button on the remote once. The hazard lights flash twice: it is stored [BL-90]
4. More remotes: press unlock, then lock on the driver door lock switch, then press any button on the next remote once; the hazard lights flash twice. At most five can be stored, a sixth erases the oldest [BL-90]
5. Open the driver door to finish, then test every remote [BL-90]
6. Lost a remote: erase it. Without a scan tool, register one remote five times, that pushes out all old ones. Then register the others [BL-91]
- This is only the remote. The chip in the key that lets the engine start is a separate system, see the sheet Security light [BL-151]
