# [GW-19] Fault finding, part 1 of 3: Window does not go up or down, stops, or one-touch does not work — quick checks — symptom, causes and checks

Everyday words: power window faults, power window fault, window stuck down, window won't go up, window motor dead, window doesn't drop when opening door, auto up not working, window goes back down, window slow, window clunk, window grinding noise.
1. Window stuck open in the rain: do not pull at the glass. Tape plastic over the opening (general advice, not from the manual)
2. None of the windows works: 40A link F, 10A fuse No. 18, and 10A fuse No. 1 (ignition) [GW-19]
3. Only the passenger switch does nothing, driver's switch moves that window: window lock button pressed [GW-20]. Button off and still dead: motor and its wires are proven good, test the PASSENGER switch, its feed and its ground (general advice, not from the manual)
4. Normal: the glass drops a little when the door opens and rises when it closes. It needs a good door switch and learned end positions [GW-31] [GW-53]
5. One-touch lost, or the glass no longer moves with the door after work on the window: set the end positions, last stage
6. Glass stops and goes back down: dirt or a worn rubber channel, or the glass sits crooked [GW-30]. Clean the channels, silicone spray (general advice, not from the manual). Still turns back: limit switch set, then limit switch circuit [GW-34], then encoder circuit [GW-37]. It still moves both ways: do not buy a motor yet (general advice, not from the manual)
7. Slow and weak in both directions: dry channels or a worn motor, known on this car [known issues]
- Clunk or grinding on the way: regulator cable, loose glass or regulator bolts. Look with the door panel off, do not turn the glass adjusting bolts for a noise (general advice, not from the manual)
8. Tap on the inner door panel while a helper holds the switch: it moves = motor worn (general advice, not from the manual)

# [GW-33] Fault finding, part 2 of 3: Window does not go up or down, stops, or one-touch does not work — one window dead: electrical test — symptom, causes and checks

Everyday words: power window faults, power window fault, window stuck down, window won't go up, window motor dead, window doesn't drop when opening door, auto up not working, window goes back down, window slow, window clunk, window grinding noise.
- Door panel off, see the sheet Door panel. Ignition ON [GW-33]
- Driver motor plug D9, plugged in, measured to ground [GW-33]. Passenger motor plug D38 is the same [GW-33]:
1. Switch UP: terminal 2 (blue, L) battery voltage, terminal 1 (green, G) 0 V [GW-33]
2. Switch DOWN: terminal 1 battery voltage, terminal 2 0 V [GW-33]
3. Voltage right but no movement: replace the motor [GW-33]. See the sheet Window motor
4. No voltage: contact of the two wires from switch to motor. Driver: switch D7 terminals 8 and 11 to D9 terminals 2 and 1 [GW-33]. Passenger: switch D37 terminals 8 and 9 to D38 terminals 2 and 1 [GW-34]
5. Wires good: feed of the driver switch: D7 terminals 1 and 10 battery voltage with ignition ON, terminal 15 contact to ground [GW-46]
6. Feed and wires good: driver window main switch [GW-30]. Passenger side: check its switch feed and the data line first [GW-30]
- Wires often break in the rubber sleeve between door and body: bend it and watch for changes (general advice, not from the manual)

# [LT-26] Fault finding, part 3 of 3: Window does not go up or down, stops, or one-touch does not work — one-touch or automatic drop does not work, setting the end positions — symptom, causes and checks

Everyday words: power window faults, power window fault, window stuck down, window won't go up, window motor dead, window doesn't drop when opening door, auto up not working, window goes back down, window slow, window clunk, window grinding noise.
- Glass no longer drops when the door opens: until it is repaired lower the window a little by the switch BEFORE every opening and closing, or the glass hits the body [LT-26]
- Manual up and down works but one-touch does not: motor position sensor (encoder) circuit, then the switch [GW-31]
- Drop and rise with the door does not work: door switch first, then set the end positions, then the limit switch [GW-31]
1. Door open: hold the switch up until the glass is fully closed [GW-53]
2. Sit inside, close the door so its switch is fully pressed [GW-53]
3. Press and hold the reset switch on the motor. While holding it, hold the window switch down until the glass is fully open [GW-53]
4. Let go of the reset switch, hold the window switch up until fully closed [GW-53]
5. Open the door: the glass must drop a little [GW-53]
- Never use one-touch during this, and hold the switch until the glass has fully stopped [GW-53]. The reset did not cure it in some reported cases: then suspect the motor [known issues]
- Limit switch check, driver: plug D9 terminal 5 about 0 V with the window open, about 5 V fully closed [GW-34]
