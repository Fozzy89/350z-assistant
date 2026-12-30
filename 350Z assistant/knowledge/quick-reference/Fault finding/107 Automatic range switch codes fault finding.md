# [AT-86] Fault finding, part 1 of 2: Automatic gearbox: position switch code P0705 and manual mode switch code P1815 — position switch P0705 — symptom, causes and checks

Everyday words: P0705, P1815, transmission range sensor, PRNDL wrong, no gear display, manual mode doesn't work, paddle, inhibitor switch.
- P0705: the gearbox computer gets an impossible lever position [AT-86]. Blink number 9 [AT-102]. Light after two trips [EC-50]
- What you notice: no position in the display, no reversing lights, the starter does not turn; the car drives as in D [AT-40]
- Drive only to the repair. Each time you PARK it set the parking brake, the display cannot be trusted; it may not start again (general advice, not from the manual)
1. Lever adjustment first: it must click into each position and match, sheet Automatic shift lever and shift lock [AT-206]
2. A scan tool with gearbox data: the shown position must follow the lever: N/P, R, D [AT-104]
3. Right in all positions: clear, drive, read again [AT-104]
4. Wrong: test you can do from outside, at the gearbox plug F6, vehicle side, key OFF, unplugged: terminals 1 and 2 battery voltage, 6 no voltage; key ON: 6 battery voltage too; 5 and 10 ground [AT-163]. Look into the plug for bent or wet pins [AT-104]
5. All good: the fault is INSIDE the gearbox. Only with the oil pan and valve body out: small harness between position switch F505 and computer F503: continuity 1 to 13, 2 to 11, 3 to 12, 5 to 14 [AT-105]. A shop job for most owners
6. Harness bad: replace it. Harness good: valve body with computer [AT-105], sheet Automatic valve body and TCM
7. Proof: drive at least 2 seconds with a little gas in D, read again [AT-102]

# [AT-157] Fault finding, part 2 of 2: Automatic gearbox: position switch code P0705 and manual mode switch code P1815 — manual mode switch P1815 — symptom, causes and checks

Everyday words: P0705, P1815, transmission range sensor, PRNDL wrong, no gear display, manual mode doesn't work, paddle, inhibitor switch.
- P1815: impossible signals from the switches in the shift lever for 1 second or more [AT-157]. It does not turn on the check engine light and does not blink in the A/T CHECK light [EC-51] [AT-93]. Safe to drive in D (general advice, not from the manual)
1. Without a scan tool: drive in manual mode, shift + and - through the gears: the display and the real gear must agree each time [AT-160]
2. Something under the console, coins or a drink? The switches are in the lever unit (general advice, not from the manual)
3. Test the switches at the lever plug M47, key OFF, plug off [AT-161]:
- lever in D: 9 and 10 connected. Lever in the manual gate: 6 and 9 connected [AT-161]
- held to +: 8 and 9 connected. Held to -: 7 and 9 connected [AT-161]
4. One wrong: replace the lever unit, sheet Automatic shift lever and shift lock
5. All right: plug pins, wires from the lever to the gearbox computer or meter unit, then power supply test [AT-160] [AT-161]
6. Proof: lever in the manual gate, drive at least 2 seconds, read again [AT-157]
