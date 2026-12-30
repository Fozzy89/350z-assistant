# [EC-520] Fault finding, part 1 of 2: Park/neutral position switch code P0850 — meaning, first checks — symptom, causes and checks

Everyday words: P0850, neutral switch, PNP switch, park neutral switch code, neutral safety switch.
- The engine computer (ECM) must see the difference between neutral (automatic: P or N) and a gear. P0850: this signal never changed while starting and driving [EC-520]. Light after two trips [EC-50]
- Safe to drive; idle may be a little odd and the cruise control may not work (general advice, not from the manual)
1. Automatic: read the gearbox codes first, P0705 goes first [EC-525]. Does the starter turn in P and N? No: sheet No crank [EC-525]
2. Voltage at ECM 109 (BR, brown) to body ground, key ON: it must CHANGE between neutral and a gear, one time battery voltage, one time about 0V [EC-521] [EC-523]
3. The manual contradicts itself about which is which: battery voltage in neutral [EC-113] [EC-523], about 0V in neutral [EC-521]. What counts is that it switches (general advice, not from the manual)
4. A scan tool shows it as P/N position switch: ON in neutral, OFF in gear [EC-520]

# [EC-525] Fault finding, part 2 of 2: Park/neutral position switch code P0850 — automatic, and proof for both — symptom, causes and checks

Everyday words: P0850, neutral switch, PNP switch, park neutral switch code, neutral safety switch.
1. Automatic: key OFF, battery minus off, gearbox plug and ECM plug off [EC-525] [EC-19]. Gearbox plug terminal 9 to ECM 109: continuity, no contact to ground or power [EC-525]
2. Bad: connectors F102 and M72, then the wire [EC-525]
3. Good: the switch is inside the gearbox with the gearbox computer, sheet Automatic range switch codes
4. All plugs on, ECM lever fully locked [EC-19], battery on, sheet Relearns, clear the code
5. Proof: warm engine, drive over 64 km/h (40 MPH) for 60 seconds in a gear that keeps it above 1,400 rpm, read, also pending codes [EC-520]
