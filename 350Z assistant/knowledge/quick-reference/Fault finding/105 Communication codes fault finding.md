# [EC-716] Fault finding, part 1 of 4: Communication codes between the computers (CAN) U1000, U1001, U1010 — scanner has no power or will not connect — symptom, causes and checks

Everyday words: U1000, U1001, U1010, CAN communication, lost communication, many warning lights at once, everything went crazy, scan tool cannot connect, scanner has no power, scanner plug dead, OBD plug, data link connector fuse, check U1000 without Nissan tool, multimeter test.
1. Fuse No. 89 (10A) in the engine bay module feeds pin 16 of the scan tool plug, only with the key ON [EC-716]
2. Key ON, meter from pin 16 to the body: battery voltage. Then look for bent pins (general advice, not from the manual)
3. Power there but no connection: another scanner or cable first, then the wires below (general advice, not from the manual)

# [LAN-4] Fault finding, part 2 of 4: Communication codes between the computers (CAN) U1000, U1001, U1010 — meaning, safe to drive, easy checks — symptom, causes and checks

Everyday words: U1000, U1001, U1010, CAN communication, lost communication, many warning lights at once, everything went crazy, scan tool cannot connect, scanner has no power, scanner plug dead, OBD plug, data link connector fuse, check U1000 without Nissan tool, multimeter test.
- The computers talk over two thin wires, CAN-H and CAN-L [LAN-4]. U1000 or U1001: silence for 2 seconds or more [EC-151]. U1010: the engine computer (ECM) failed its own communication check [EC-154]
- U1000: light at once. U1001: no light. U1010: light only with the automatic [EC-48]
- Repair U codes before all others [EC-87]. P0500 (no speed signal) and P1212 can come from the same silent line: read again after the U code is gone, before testing them (general advice, not from the manual)
- Runs, brakes and lights normal: drive to the repair. Several things dead or the ABS and gearbox warnings on: do not drive far, no fast driving (general advice, not from the manual)
1. Not back after clearing: finished. Often left over from a weak battery, a blown fuse, or a plug pulled with the key ON: the line itself is good then [LAN-7]. Charge the battery, all fuses good, clear ALL computers, drive, read again
2. Came after a repair or a new radio or alarm: undo that first, sheet Aftermarket parts faults
4. What is dead shows the place: only one unit silent: its own plug, fuse and ground. Nearly everything dead: the two wires touch each other or ground [LAN-9]
- U1010 alone and always back after clearing: the manual replaces the ECM [EC-155], sheet Engine computer codes

# [EC-125] Fault finding, part 3 of 4: Communication codes between the computers (CAN) U1000, U1001, U1010 — test at the scan tool plug with a multimeter — symptom, causes and checks

Everyday words: U1000, U1001, U1010, CAN communication, lost communication, many warning lights at once, everything went crazy, scan tool cannot connect, scanner has no power, scanner plug dead, OBD plug, data link connector fuse, check U1000 without Nissan tool, multimeter test.
- A good test without a scan tool. Plug M8 under the driver side dash near the hood opener [EC-125], terminals 6 and 14 [LAN-71]
- STOP: key OFF and battery minus off first [LAN-3], measure ohms only, no test lamp, no battery voltage on these pins: the limit is 7.0 V [LAN-3]
1. Terminal 6 to 14: about 54 – 66 Ω is good [LAN-71]
2. At the scan tool plug about 120 Ω: one of the two end units, engine computer or engine bay box (IPDM E/R), is not connected, or a wire is broken on the way [LAN-5] [LAN-75]
3. Almost no resistance: the two wires touch each other. Pin 6 or 14 connected to ground: short to ground, both with all unit plugs off [LAN-74]
4. Very high: open at the plug itself, or both ends missing (general advice, not from the manual)
5. A short: unplug one unit after the other, first those with a new part or water, and look when it goes away. Engine computer and IPDM E/R last [LAN-75]
6. Always battery minus off before a unit is unplugged; with the airbag unit leave it to a shop

# [LAN-70] Fault finding, part 4 of 4: Communication codes between the computers (CAN) U1000, U1001, U1010 — test one unit, repair, proof — symptom, causes and checks

Everyday words: U1000, U1001, U1010, CAN communication, lost communication, many warning lights at once, everything went crazy, scan tool cannot connect, scanner has no power, scanner plug dead, OBD plug, data link connector fuse, check U1000 without Nissan tool, multimeter test.
- Battery minus off, its plug off, measure in the car side plug between the two terminals. These should read about 54 – 66 Ω [LAN-70]:
1. Automatic gearbox plug F6, terminals 3 and 8 [LAN-70]
2. Body computer (BCM) M90, terminals 39 and 40 [LAN-70]
3. Meter unit (unified meter and A/C amp.) M48, terminals 1 and 11 [LAN-71]
4. Steering angle sensor M22, terminals 4 and 5 [LAN-72]
5. ABS unit without VDC E51, terminals 20 and 23 [LAN-73]. VDC unit B114, terminals 61 and 63 [LAN-69]
- The two end units read about 108 – 132 Ω: engine computer plug M71, terminals 114 and 113 [LAN-68]; IPDM E/R plug E9, terminals 48 and 49 [LAN-73]
6. Good reading but this unit is silent: its power and ground, then the unit itself [LAN-69]
7. Repair of these wires: solder and tape, keep them twisted, no wire laid past the damage [LAN-3]
8. Battery on, clear all computers, key ON 3 seconds, read [EC-151]. Engine computer was unplugged: sheet Relearns
- The rest of the line test needs the dealer tool (general advice, not from the manual)
