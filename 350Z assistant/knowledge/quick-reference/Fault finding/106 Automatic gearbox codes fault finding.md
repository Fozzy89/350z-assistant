# [AT-92] Fault finding, part 1 of 4: Automatic gearbox: read the codes by the blinking A/T CHECK light without a scan tool, meaning of each blink, erase, power supply test, P0700 — read the codes without a scan tool — symptom, causes and checks

Everyday words: read transmission codes without scanner, A/T CHECK light, transmission blink codes, P0700, TCM code, transmission computer.
- A/T CHECK is NOT the check engine light [AT-92]
- Give him ALL the steps in this order, never shortened: one missing and the light does not count
- The gearbox computer (TCM) sits inside the gearbox and has its own code memory. Some codes also show in the engine computer [AT-37]. P0700 = the gearbox computer itself reports a fault: read its own codes here first, then the part "P0700, and before you buy a computer" [AT-101]. A cheap scan tool sees only those, the blinking light shows them all but three: P0700, P1721 and P1815 do not blink [AT-101] [AT-139] [AT-157]
1. Lever in P, warm up the engine. Ignition ON and OFF at least twice, leave it OFF, wait 10 seconds [AT-92]
2. Ignition ON, engine off: the A/T CHECK light must come on for about 2 seconds [AT-92]. If not: meter or power supply, last part [AT-172]
3. Ignition OFF. Hold the shift lock release button and move the lever from P to D [AT-92]. Without steps 3 and 4 the light never starts to count
4. Foot off the accelerator, press the brake, ignition ON, do not start, wait 3 seconds [AT-92]
5. Lever to the manual gate, release the brake, lever back to D [AT-92]
6. Press the brake, release it, press the accelerator to the floor and let go [AT-92]
7. Count: the light goes through its numbers and one is lit for longer: that number is the fault [AT-93]
8. Does not start: do it again exactly. Still not: position switch, manual gate switch, brake light switch or throttle signal has the fault [AT-92]

# [AT-93] Fault finding, part 2 of 4: Automatic gearbox: read the codes by the blinking A/T CHECK light without a scan tool, meaning of each blink, erase, power supply test, P0700 — what the numbers mean — symptom, causes and checks

Everyday words: read transmission codes without scanner, A/T CHECK light, transmission blink codes, P0700, TCM code, transmission computer.
- A number without longer light is good (general advice, not from the manual). List of the factory [AT-93]:
- 1 speed sensor in the gearbox (P0720), 2 direct clutch solenoid (P1762), 3 torque converter solenoid or lock-up (P0740, P0744) [AT-93]
- 4 line pressure solenoid (P0745), 5 input clutch solenoid (P1752), 6 front brake solenoid (P1757) [AT-93]
- 7 low coast brake solenoid (P1772, P1774), 8 high and low reverse clutch solenoid (P1767) [AT-93]
- 9 position switch (P0705), 10 fluid temperature sensor (P1710), 11 turbine sensor (P0717) [AT-93]
- 12 interlock (P1730), 13 engine brake in 1st gear (P1731), 14 start signal (P0615) [AT-93]
- 15 accelerator signal (P1705), 16 engine speed signal (P0725), 17 communication (U1000) [AT-93]
- 18 to 22: gears 1, 2, 3, 4, 5 (P0731 to P0735) [AT-93]
- 17 together with others: repair 17 first, sheet Communication codes [AT-93] [AT-40]
- The start signal: does the starter turn in P and N, and only there? Sheet No crank
- Details: sheets Automatic range switch codes, Automatic sensor codes, Automatic gear codes, Automatic solenoid codes

# [AT-93] Fault finding, part 3 of 4: Automatic gearbox: read the codes by the blinking A/T CHECK light without a scan tool, meaning of each blink, erase, power supply test, P0700 — erase, and power supply test for ALL gearbox codes — symptom, causes and checks

Everyday words: read transmission codes without scanner, A/T CHECK light, transmission blink codes, P0700, TCM code, transmission computer.
- Erase: switching the ignition OFF after the blink reading erases the memory: write the numbers down first [AT-93]. Codes in the engine computer are cleared separately, with a scan tool [AT-38]
- Test the supply before anybody sells you a valve body. The manual does this for almost every gearbox code [AT-163]:
1. Battery charged, terminals tight
2. Key OFF, round plug at the gearbox off (connector F6) [AT-163]. Car safely on stands, exhaust cool
3. Car side: terminals 1 and 2 to ground: battery voltage, always. Terminal 6: 0 V with key OFF, battery voltage with key ON [AT-163]
4. Missing: 10 A fuse No. 32 beside the battery, 10 A fuse No. 83 in the engine bay box (IPDM E/R), then the wires [AT-164]
5. Terminals 5 and 10 to ground: continuity [AT-164]
6. Look into both halves of the plug: fluid, bent, burnt or loose pins? Clean and dry them (general advice, not from the manual)
7. Plug on, locked. Clear, drive, read again

# [AT-101] Fault finding, part 4 of 4: Automatic gearbox: read the codes by the blinking A/T CHECK light without a scan tool, meaning of each blink, erase, power supply test, P0700 — P0700, and before you buy a computer — symptom, causes and checks

Everyday words: read transmission codes without scanner, A/T CHECK light, transmission blink codes, P0700, TCM code, transmission computer.
- P0700 in this car means the gearbox computer itself reports a fault [AT-101]. On other cars it only means "look in the gearbox"; so read the gearbox codes too (general advice, not from the manual)
- Light at once [EC-50]. In safety mode the gearbox stays in 2nd, 4th or 5th gear [AT-40]: short, gentle drive to the repair (general advice, not from the manual)
1. Clear the codes, key OFF at least 10 seconds, start, idle at least 2 seconds, read [AT-101]
2. Not back: finished [AT-101]
3. Back: do the power supply test in the part before, repair what is found, repeat (general advice, not from the manual)
4. Still back: the manual replaces the valve body with its computer as one piece [AT-101], sheet Automatic valve body and TCM. It can be done with the gearbox in the car
5. A shop with the dealer tool should tell you beforehand whether the new one must be programmed (general advice, not from the manual)
