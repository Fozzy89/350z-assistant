# [AT-108] Fault finding, part 1 of 4: Automatic gearbox sensor codes P0710, P1710, P0717, P0720, P0725, P1705, P1721 — what each code means, what to do first — symptom, causes and checks

Everyday words: transmission speed sensor code, P0717, P0720, P0725, P1705, P1710, P0710, P1721, turbine sensor, revolution sensor, transmission fluid temperature sensor.
- P0720, blink 1: speed sensor of the gearbox (revolution sensor) [AT-108]. The speedometer can still work: it gets its speed from the ABS unit, not from this sensor [DI-4]. New sensor: big job, the rear extension of the gearbox comes off [AT-235] [AT-236]. P0717, blink 11: turbine sensors, input speed [AT-106]. With these there is no 5th gear and no manual mode [AT-40] [AT-41]
- P0710, in the gearbox memory P1710, blink 10: fluid temperature sensors [AT-134]
- P0725, blink 16: engine speed signal does not arrive [AT-113]. P1705, blink 15: accelerator signal does not arrive [AT-131]. P1721, no blink: speed from the meter unit does not arrive [AT-139]
- P0717, P0720, P0710: light after two trips [EC-50]
- Drives, but fewer gears: go gently, not far, to the repair (general advice, not from the manual)

# [AT-94] Fault finding, part 2 of 4: Automatic gearbox sensor codes P0710, P1710, P0717, P0720, P0725, P1705, P1721 — tests from outside, before the gearbox is opened — symptom, causes and checks

Everyday words: transmission speed sensor code, P0717, P0720, P0725, P1705, P1710, P0710, P1721, turbine sensor, revolution sensor, transmission fluid temperature sensor.
1. U1000 or blink 17 there too: repair that first [AT-94] [AT-40]
2. P0717 together with P1730 while stuck in 2nd gear is a false alarm: repair P1730 [AT-41]
3. P1705: read the engine codes, repair throttle and pedal codes first, sheet Throttle codes [AT-132]
4. P1721: speedometer and meter unit, sheet Vehicle speed codes [AT-140]
5. Fluid level and look of the fluid, sheet Automatic fluid (general advice, not from the manual)
6. The test you can do from outside, the manual's step for all of them [AT-106] [AT-111]: gearbox plug F6 unplugged, vehicle side, key OFF: terminals 1 and 2 battery voltage, 6 no voltage; key ON: 6 battery voltage too; 5 and 10 ground [AT-163]. Look for bent or wet pins

# [AT-111] Fault finding, part 3 of 4: Automatic gearbox sensor codes P0710, P1710, P0717, P0720, P0725, P1705, P1721 — P0720, P0717, P0710: repair inside the gearbox, can I change the revolution sensor (speed sensor) myself — symptom, causes and checks

Everyday words: transmission speed sensor code, P0717, P0720, P0725, P1705, P1710, P0710, P1721, turbine sensor, revolution sensor, transmission fluid temperature sensor.
- Pan and valve body come out, sheet Automatic valve body and TCM
- Everything here is INSIDE the gearbox, no plug can be reached from outside [AT-111]
1. P0720, valve body out first: small harness between plug F505 and the computer F503: continuity 8 to 20, 9 to 17, 10 to 16 [AT-111]. Bad: replace the harness [AT-111]
2. Harness good: new revolution sensor. Shop job: ATF out, exhaust and propeller shaft off [AT-235], oil pan, rear mount and rear extension off with the gearbox on a jack [AT-236] [AT-237]. Code back: valve body with computer [AT-112]
3. P0717: these sensors cannot be bought alone. The manual replaces the valve body with computer [AT-107]
4. P0710, sensor 1 at F505 terminals 6 and 7: about 15 kΩ at 0 °C (32 °F), 6.5 at 20 (68), 0.9 at 80 (176) [AT-138]. Bad: valve body with computer [AT-136]
5. P0710, sensor 2 at F507 terminals 1 and 2: about 10 kΩ at 0 °C (32 °F), 4 at 20 (68), 0.5 at 80 (176) [AT-138]. Bad: only this sensor is replaced [AT-137], the valve body stays in
6. On a scan tool, fluid at 20°C (68°F): sensor 1 about 2.7 V, sensor 2 about 2.5 V [AT-84]

# [AT-38] Fault finding, part 4 of 4: Automatic gearbox sensor codes P0710, P1710, P0717, P0720, P0725, P1705, P1721 — proof drive, only AFTER the repair — symptom, causes and checks

Everyday words: transmission speed sensor code, P0717, P0720, P0725, P1705, P1710, P0710, P1721, turbine sensor, revolution sensor, transmission fluid temperature sensor.
- After the repair clear the codes in both computers, gearbox and engine [AT-38]. Drive safely, always in D, then read:
1. P0720, after the repair: at least 5 seconds over 30 km/h (19 MPH), then 5 seconds at 3,500 rpm or more, uphill is best [AT-108]
2. P0717: at least 5 seconds over 40 km/h (25 MPH), 1,500 rpm or more, in 4th or 5th gear [AT-106]
3. P0710: at least 10 minutes in total over 10 km/h (6 MPH) [AT-134]
4. P0725: at least 10 seconds over 10 km/h (6 MPH) [AT-113]
5. P1705: idle for 1 second [AT-131]
6. P1721: over 30 km/h (19 MPH) with light gas [AT-139]
- P0725 comes back without U1000: ignition signal of the engine first [AT-114], then the power supply of the gearbox [AT-114], last the valve body with computer
