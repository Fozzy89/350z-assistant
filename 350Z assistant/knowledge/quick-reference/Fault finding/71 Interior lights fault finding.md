# [LT-130] Fault finding, part 1 of 4: Map light, key hole light, luggage or trunk light stay on, stay off or fade — normal behavior first — symptom, causes and checks

Everyday words: dome light wont turn off, interior light stays on, cabin light dead, trunk light, light drains battery, interior lights dim after closing the door.
- Safe to drive (general advice, not from the manual)
1. Map light switch at DOOR: the light stays on up to 30 seconds after you unlock, close the door or pull the key, then fades. Normal [LT-130]
2. It goes off early when the driver door is locked, the driver door is opened again or the ignition is on [LT-131]
3. Left on with the ignition off: the body computer (BCM) switches the inside lights off after 30 minutes to save the battery [LT-131]
4. After that they stay dark until a door is opened, a lock is used or the key is put in or pulled out [LT-131]
5. Fuses if nothing inside lights up: 10A No. 18 and 10A No. 21 behind the lid beside the driver's left foot, 40A fusible link F in the engine bay [LT-129] [PG-85]. The lamps are fed by 18 and link F, fuse 21 only the key switch [LT-129]: to stop a lamp that drains the battery, 21 does not help. A light that STAYS ON is not a fuse: next part

# [LT-153] Fault finding, part 2 of 4: Map light, key hole light, luggage or trunk light stay on, stay off or fade — light stays on — symptom, causes and checks

Everyday words: dome light wont turn off, interior light stays on, cabin light dead, trunk light, light drains battery, interior lights dim after closing the door.
- Battery off overnight to save it: open both windows FIRST, and with the battery off never move a door while its window is fully up, the glass can damage the roof panel [LT-153]
1. Check the light's own switch: ON or DOOR [LT-130]
2. Put it at DOOR and push on each closed door from outside. Light goes out: door switch or door fit (general advice, not from the manual)
3. Door switches at the body computer: driver door plug B83 terminal 62, passenger door plug M90 terminal 12 (both are plugs of the BODY COMPUTER, not of the switch). Closed about 5 V, open about 0 V [BL-141]
4. Closed door reads 0 V: unplug that door switch. Voltage comes back: replace the switch. It stays at 0 V: the wire touches ground (general advice, not from the manual)
5. Door switches good, light still on: the ground wire of the map light touches ground, or the body computer. Wire: body computer plug M91 terminal 48 to the map light plug, coupe terminal 2 [LT-146], roadster terminal 3 [LT-148]

# [LT-153] Fault finding, part 3 of 4: Map light, key hole light, luggage or trunk light stay on, stay off or fade — map light does not come on — symptom, causes and checks

Everyday words: dome light wont turn off, interior light stays on, cabin light dead, trunk light, light drains battery, interior lights dim after closing the door.
1. Bulb: 12V - 8W. Open both windows, take the battery negative cable off, pry the lens off with a clip tool, pull the bulb [LT-153]
- CAUTION: with the battery off, never open or close a door while its window is fully up, the glass can damage the roof panel [LT-153]
2. Works at ON but not at DOOR: door switches or the wire to body computer terminal 48 [LT-146] [LT-148]
3. Never works: ignition ON, battery voltage at the map light plug? Coupe plug R52 terminal 3 [LT-144], roadster plug R53 terminal 2 [LT-146]
4. No voltage there: check the wire to body computer plug M91 terminal 41, and that it does not touch ground [LT-145] [LT-147]. The same terminal also feeds the key hole light, the mirror lights and the luggage or trunk light [LT-129]
5. All of those dead together: one of them is shorted, or the body computer is at fault. Unplug them one by one (general advice, not from the manual)

# [LT-149] Fault finding, part 4 of 4: Map light, key hole light, luggage or trunk light stay on, stay off or fade — luggage light (coupe), trunk light (roadster), key hole light — symptom, causes and checks

Everyday words: dome light wont turn off, interior light stays on, cabin light dead, trunk light, light drains battery, interior lights dim after closing the door.
1. Bulb first [LT-149] [LT-151]
2. Coupe luggage light: ignition ON, battery voltage at plug T13 terminal 1, terminal 2 goes to body computer plug B83 terminal 64 [LT-150] [LT-151]
3. Trunk light needs the switch in the trunk lock: at the lock, plug T47 terminal 1 must have contact to ground [BL-84]
4. Key hole light: plug M26 terminal 1 is fed by body computer plug M91 terminal 41, terminal 2 goes to body computer plug M90 terminal 1 [LT-149]
5. Voltage and wires good: replace the body computer only as the last step [LT-150]
