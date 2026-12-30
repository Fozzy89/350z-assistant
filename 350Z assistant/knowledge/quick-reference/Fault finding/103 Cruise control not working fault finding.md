# [EC-51] Fault finding, part 1 of 3: Cruise control (ASCD) does not switch on, does not set or drops out; codes P1564, P1572, P1574 — what the lights say, easy checks — symptom, causes and checks

Everyday words: cruise control won't set, cruise light blinking, cruise doesn't work, ASCD, P1564, P1572, cruise cuts out.
- Safe to drive; just do not use it until it is repaired (general advice, not from the manual). Its codes P1564, P1572 and P1574 do NOT turn the check engine light on [EC-51]
1. Normal: works only from about 40 km/h (25 MPH) to 144 km/h (89 MPH) [EC-30]. MAIN: CRUISE light on. SET/COAST: SET light on [EC-30]
2. Normal: it switches off with brake, clutch, neutral, two buttons at once, when traction control works, or 13 km/h (8 MPH) below the set speed [EC-30]
3. CRUISE light blinks slowly: engine a little too hot, check the gauge. SET light blinks quickly: a cruise fault is stored [EC-30]
4. Brake lights work and go off when you let go? [EC-632] If not: sheet Brake switch code
5. Read the codes. P0605 there too: that first [EC-602]. U codes there too: those first [EC-625]
6. P1574 (two speeds differ): sheet Vehicle speed codes
7. Any throttle code also stops the cruise control, sheet Throttle codes [EC-514]
8. MAIN does not turn the CRUISE light on: steering wheel buttons, next part. CRUISE on but SET not: pedal switches, last part (general advice, not from the manual)

# [EC-602] Fault finding, part 2 of 3: Cruise control (ASCD) does not switch on, does not set or drops out; codes P1564, P1572, P1574 — steering wheel buttons, code P1564 — symptom, causes and checks

Everyday words: cruise control won't set, cruise light blinking, cruise doesn't work, ASCD, P1564, P1572, cruise cuts out.
- P1564: a button is stuck, or its wire is open or shorted [EC-602]. Do not work at the airbag or the yellow plugs behind the steering wheel, see the sheet Steering wheel and driver airbag
1. Do all buttons click and come back up? Sticky from a drink: clean around them (general advice, not from the manual)
2. Voltage at the engine computer (ECM) 101 (G/Y, green with yellow) to body ground, key ON [EC-607] [EC-605]. The ECM is behind the passenger side lower dash panel [EC-103]
3. No button: about 4V. MAIN about 0, CANCEL about 1, SET/COAST about 2, RESUME/ACCELERATE about 3 [EC-607]. A scan tool shows the buttons as ON and OFF too
4. All right: the buttons and wires are good, look for a loose plug [EC-608]
5. Wrong: key OFF, both battery cables off, wait at least 3 minutes because of the airbag [SRS-3], plug M203 at the steering column off. Terminals 14 and 15 toward the wheel: nothing pressed about 4,000 Ω, CANCEL about 250, SET/COAST about 660, RESUME/ACCELERATE about 1,480 [EC-609]
6. Wrong there: buttons or spiral cable behind the wheel [EC-608]. Right there: wires, terminal 14 to ECM 101 and 15 to ECM 108 [EC-607] [EC-608]
7. Proof: key ON, wait 10 seconds, press each button for 10 seconds with 10 seconds between, read the codes [EC-603]

# [EC-610] Fault finding, part 3 of 3: Cruise control (ASCD) does not switch on, does not set or drops out; codes P1564, P1572, P1574 — brake and clutch pedal switches, code P1572 — symptom, causes and checks

Everyday words: cruise control won't set, cruise light blinking, cruise doesn't work, ASCD, P1564, P1572, cruise cuts out.
- P1572: the brake light switch and the cruise cancel switch disagree while you drive, or one never reports [EC-610]. Often only the adjustment of a switch (general advice, not from the manual)
1. Fuses 12 and 20 inside the car [EC-612]
2. Cancel switch at the brake pedal, unplugged, terminals 1 and 2: connected with the pedal up, open when slightly pressed [EC-624]
3. Brake light switch, terminals 3 and 4: open with the pedal up, connected when slightly pressed [EC-624]
4. Wrong: adjust the switch, test again, then replace it [EC-624]. Brake pedal gap 0.74 – 1.96 mm (0.0291 – 0.0772 in) [BR-7], job sheet Brake pedal and stop lamp switch. Clutch switch lock nut 13.3 N·m (1.4 kg-m, 10 ft-lb) [CL-6]
5. Key ON, plug side of the cancel switch, terminal 1: battery voltage [EC-617] [EC-616]. None: fuse and wire
6. ECM 126 (L/OR, blue with orange), key ON: battery voltage with the pedals up, 0V when brake or clutch is slightly pressed [EC-615] [EC-619]
7. Proof: MAIN on, drive over 30 km/h (19 MPH) for 5 seconds, then brake lightly for more than 5 seconds, read, also pending codes [EC-611]. The code can disappear with key OFF: read before you switch off [EC-610]
