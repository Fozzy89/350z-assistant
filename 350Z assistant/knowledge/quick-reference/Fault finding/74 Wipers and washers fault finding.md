# [WW-4] Fault finding, part 1 of 5: Front or rear wipers dead, stop in the middle, do not stop, or no washer fluid — before anything else — symptom, causes and checks

Everyday words: wipers not working, wipers stuck, wipers stopped halfway, intermittent wipers, washer not spraying, rear wiper dead.
- No wipers in rain: stop driving until you can see (general advice, not from the manual)
- Never run them on dry or frozen glass, free the blades by hand first (general advice, not from the manual)
- Keep fingers away from the linkage under the cowl, the motor can start (general advice, not from the manual)
- Fuses: front wipers 30A No. 73 in the IPDM E/R, washers 10A No. 84 in the IPDM E/R [WW-4]. Body computer (BCM): 40A fusible link F, 10A No. 18, 10A No. 1 [WW-18]

# [WW-18] Fault finding, part 2 of 5: Front or rear wipers dead, stop in the middle, do not stop, or no washer fluid — front wipers dead — symptom, causes and checks

Everyday words: wipers not working, wipers stuck, wipers stopped halfway, intermittent wipers, washer not spraying, rear wiper dead.
1. Fuses above, first No. 73 [WW-18]
2. They ran 10 seconds, stopped 20 seconds, did that five times and then quit: protection, the car thinks the wipers are jammed. Free the arms and the linkage, then check the stop signal, third block [WW-28]
3. Run the auto active test of the IPDM E/R, no scan tool needed, see the sheet BCM and IPDM [WW-21]
4. Wipers run in the test: the wiper switch on the column, or the data line [WW-21] [WW-22]
5. They do not run: at the IPDM E/R plug E7 during the test, terminal 21 must show battery voltage at low speed, terminal 31 at high speed [WW-22]
6. Voltage there, wires good, and motor plug E52 terminal 4 has ground: replace the wiper motor [WW-21] [WW-22]. No voltage: IPDM E/R [WW-22]
7. Motor turns but the arms do not move: watch the SHAFTS the arms sit on. Shaft turns, arm stands: arm nut or splines. Shaft does not turn: linkage off its ball joint (general advice, not from the manual)

# [WW-24] Fault finding, part 3 of 5: Front or rear wipers dead, stop in the middle, do not stop, or no washer fluid — only one speed dead, or they stop in the wrong place — symptom, causes and checks

Everyday words: wipers not working, wipers stuck, wipers stopped halfway, intermittent wipers, washer not spraying, rear wiper dead.
1. Only low speed dead: FIRST the auto active test of the IPDM E/R, sheet BCM and IPDM. Low works in the test: the wiper SWITCH on the column, not the IPDM [WW-24]. Dead there too: wire from E7 terminal 21 to motor plug E52 terminal 3 [WW-24]. Voltage on it: motor, no voltage: IPDM E/R [WW-25]
2. Only high speed dead: wire from E7 terminal 31 to motor plug E52 terminal 2, then the same rule [WW-26]
3. Only intermittent dead, or the delay dial does nothing: switch on the column, then the body computer [WW-27]
4. Wipers stop where they are when switched off: stop signal. E7 terminal 32 shows about 0 V with the wipers parked and battery voltage while they run [WW-24]
5. That voltage RIGHT: the IPDM E/R is bad, NOT the motor [WW-24]
6. That voltage WRONG and the wire good: the MOTOR is bad [WW-24]
6. Wire of the stop signal, E7 terminal 32 to motor plug E52 terminal 1: must have contact end to end and none to ground [WW-28]
- The page for the parking fault prints contact to ground as good, the page for the protection fault prints none. None is the logical one [WW-23] [WW-28]
7. Wipers never stop: column switch, then IPDM E/R [WW-29]
8. Arms park too high or low, blades hit the edge: see the sheet Front wiper arms and motor

# [WW-6] Fault finding, part 4 of 5: Front or rear wipers dead, stop in the middle, do not stop, or no washer fluid — washers — symptom, causes and checks

Everyday words: wipers not working, wipers stuck, wipers stopped halfway, intermittent wipers, washer not spraying, rear wiper dead.
1. Fluid in the tank, not frozen? One spray should start the wipers too, they make about two more wipes after you let go [WW-6]
2. Pump hums but no water: clogged jet, loose or split hose, dirty tank filter (general advice, not from the manual)
3. Pump silent: fuse 84 (10A) [WW-18]. It feeds pump terminal 2, the switch gives ground to terminal 1 [WW-4] [WW-6]
4. Voltage and ground at the pump but silent: pump, see the sheet Washer pump, tank and nozzles (general advice, not from the manual)
5. Water sprays but no wipe follows: switch signal, then the body computer [WW-27]

# [WW-37] Fault finding, part 5 of 5: Front or rear wipers dead, stop in the middle, do not stop, or no washer fluid — rear wiper (coupe) — symptom, causes and checks

Everyday words: wipers not working, wipers stuck, wipers stopped halfway, intermittent wipers, washer not spraying, rear wiper dead.
1. Intermittent means one wipe about every 7 seconds [WW-37]
2. Dead: switch on, motor plug D106, meter from terminal 4 to ground: battery voltage [WW-44]
3. Voltage there and terminal 1 has ground: replace the motor [WW-44]. No voltage: wire to body computer plug B83 terminal 70, then the body computer [WW-45]
4. Wires to the hatch break at the hinge, look at the rubber boot (general advice, not from the manual)
5. Does not park: D106 terminal 2 shows battery voltage with the wiper parked and about 0 V while it runs [WW-46]. Right: body computer. Wrong: motor [WW-46]
