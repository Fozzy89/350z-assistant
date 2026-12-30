# [BL-49] Fault finding, part 1 of 2: Coupe hatch or roadster trunk does not open with the button or remote, or does not stay up — easy things first — symptom, causes and checks

Everyday words: trunk button not working, hatch button dead, trunk wont unlock, hatch wont stay open, hatch falls down.
- Safe to drive when it is properly locked. A lid that does not latch can open while driving (general advice, not from the manual)
1. Unlock the DRIVER door first. The button only works then: its ground goes through the driver door lock [BL-49] [BL-115]
2. Remote: works only with the key out of the ignition lock [BL-63] [BL-75]
3. Open it now without power: see the sheets Hatch struts and hatch lock (coupe) and Trunk lid roadster
4. Falls down or does not stay up: gas struts. Known to get weak on the coupe [known issues]. Same two sheets
5. Listen: a click but no opening means the lock works and the lid sticks. Push down on the lid while a helper presses the button (general advice, not from the manual)

# [BL-49] Fault finding, part 2 of 2: Coupe hatch or roadster trunk does not open with the button or remote, or does not stay up — coupe: button dead (needs a multimeter) — symptom, causes and checks

Everyday words: trunk button not working, hatch button dead, trunk wont unlock, hatch wont stay open, hatch falls down.
1. Remote opens it, button does not: button side. Button plug T103 terminals 1 and 2: contact only while pressed [BL-49]
2. Wire from button terminal 1 to body computer (BCM) plug M90 terminal 30 [BL-49]
3. Button terminal 2 to driver door lock plug D11 terminal 2 [BL-49]. D11 terminal 4 to ground: GOOD contact = replace the driver door lock motor, its unlock sensor is bad; NO contact = repair the wire, not the motor [BL-50]
4. Neither opens it: body computer plug B83 terminal 68 must give battery voltage for a moment [BL-50]. No voltage with a good button: body computer
5. Voltage there: wire to opener plug T11 terminal 1 [BL-50], and T11 terminal 2 to ground. Both good: replace the opener motor [BL-51]

