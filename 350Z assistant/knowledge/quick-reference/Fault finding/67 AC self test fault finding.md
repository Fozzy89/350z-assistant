# [ATC-46] Fault finding, part 1 of 4: A/C self test without a scan tool: how to start it and what the lights mean — how to start it, the four steps — symptom, causes and checks

Everyday words: ac diagnostic mode, read ac codes, climate control self diagnosis, hold ac button, blend door test, ac light blinking, recirculation light blinking.
- Engine running, or at least a battery above 12 V: a weak battery gives false errors [ATC-46]
1. Fan dial OFF, temperature dial at 25°C (75°F) [ATC-45]
2. Ignition from OFF to ON (start the engine). Within 10 seconds press the A/C button and hold it at least 5 seconds [ATC-45]
3. Step 1, fan dial OFF: the lights of the A/C and the intake (recirculation) buttons must light [ATC-46]
4. Step 2, fan dial to AUTO and MODE dial to AUTO: sensor test. The recirculation light blinks about 25 seconds. Then A/C light ON = all sensors good, OFF = a fault [ATC-46] [ATC-47]
5. Step 3 (only after lines 1 and 2 started the test), fan dial at a low speed (1st to 12th): door motor test. The recirculation light BLINKS about 50 seconds, that is the test running, not a fault. A/C light ON = door motors good [ATC-47]
6. Step 4, fan dial at a high speed (13th to 25th): every part is run, next stage [ATC-47]
7. Turning the fan dial back and forth changes the step. End: press the intake button or ignition OFF [ATC-45]
- Test does not advance from step 1 to 2 or back: control panel faulty [ATC-46]

# [ATC-49] Fault finding, part 2 of 4: A/C self test without a scan tool: how to start it and what the lights mean — step 2 and 3: which part is faulty — symptom, causes and checks

Everyday words: ac diagnostic mode, read ac codes, climate control self diagnosis, hold ac button, blend door test, ac light blinking, recirculation light blinking.
- Step 2 failed: stay in step 2 and turn the MODE dial. A/C light OFF in that position names the part [ATC-49]:
- VENT = outside (ambient) sensor. B/L = inside sensor. FOOT = sun sensor. D/F = evaporator (intake) sensor. DEF = air mix door motor [ATC-49]
- Sun sensor shows a fault indoors by itself: test in sunshine or with a lamp over 60 W at the sensor [ATC-49]
- Step 3 failed (fan dial low, the MODE dial does not matter here): recirculation light ON = mode door motor. Fresh air light ON = intake door motor [ATC-49]
- Sensor test, unplugged, across its two terminals: at 20°C (68°F) outside sensor (plug E34) 2.65 kΩ [ATC-94]; inside sensor (plug M42) 2.65 kΩ [ATC-96]; evaporator sensor (plug M255) 2.57 kΩ [ATC-101]
- At 25°C (77°F): outside 2.19 kΩ [ATC-94], inside 2.19 kΩ [ATC-96], evaporator 2.12 kΩ [ATC-101]
- Sensor values good: its wire to the meter and A/C amplifier, then the amplifier [ATC-96] [ATC-101]

# [ATC-48] Fault finding, part 3 of 4: A/C self test without a scan tool: how to start it and what the lights mean — step 4: everything runs, check it with hand and ear — symptom, causes and checks

Everyday words: ac diagnostic mode, read ac codes, climate control self diagnosis, hold ac button, blend door test, ac light blinking, recirculation light blinking.
- Turn the MODE dial and compare [ATC-48]:
- AUTO: air from the center vents, recirculation, cold, slow fan, compressor on
- VENT: the same, second vent position
- B/L: vents and feet, recirculation, cold, compressor off
- FOOT: feet, outside air, hot, compressor off
- D/F: feet and windshield, outside air, hot, faster fan, compressor on
- DEF: windshield, outside air, hot, fan fastest, compressor on [ATC-48]
- What does not follow is the fault [ATC-48]: air comes from the wrong place = mode door motor; no change between inside and outside air = intake door motor; no change hot and cold = air mix door motor; fan = fan motor circuit; compressor = clutch circuit, sheet AC blows warm
- Which motor is bad: ignition OFF, unplug only ONE of the three door motors, ignition ON. The other two now work: the UNPLUGGED one is bad. Plug it in again before you unplug the next. Never works: unified meter and A/C amp. [ATC-59]
- Door motors share one data line. If several fail together, check that line and the plugs before buying motors (general advice, not from the manual)

# [ATC-50] Fault finding, part 4 of 4: A/C self test without a scan tool: how to start it and what the lights mean — change the temperature the A/C aims for — symptom, causes and checks

Everyday words: ac diagnostic mode, read ac codes, climate control self diagnosis, hold ac button, blend door test, ac light blinking, recirculation light blinking.
- Set temperature feels too warm or cold: it can be shifted up to 3°C (6°F) up or down [ATC-50]
1. Fan dial OFF, ignition ON, within 10 seconds hold the intake button at least 5 seconds [ATC-50]
2. Each press of the intake button moves one step: 0, +1, +2, +3, then -3, -2, -1°C, back to 0 [ATC-50]
3. All three lights off = 0. Only A/C light = +1. Only recirculation light = +2. Recirculation and A/C = +3. Fresh air light on too = minus: with A/C -1, with recirculation -2, all three on = -3 [ATC-50]
4. End: press the A/C button or ignition OFF [ATC-45]
5. Lost after disconnecting the battery [ATC-50]
