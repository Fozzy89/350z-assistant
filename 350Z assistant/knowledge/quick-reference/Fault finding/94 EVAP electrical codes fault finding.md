# [EC-50] Fault finding, part 1 of 5: Fuel vapor system (EVAP) electrical codes: purge valve P0443, P0444, P0445, vent valve P0447, P0448, tank pressure sensor P0451, P0452, P0453 — purge valve P0443, P0444, P0445 — symptom, causes and checks

Everyday words: purge valve circuit, vent valve circuit, EVAP pressure sensor code, P0444, P0447, P0448, P0452, P0453.
- Leak codes P0455, P0456, P0442 and P0441 are in the sheet EVAP codes
- Safe to drive if nothing smells of fuel (general advice, not from the manual). Light after two trips [EC-50]
- P0443: purge valve on the plenum stuck open, or hoses wrong [EC-424]. P0444: its circuit open, P0445: shorted [EC-432]
1. Plug and hoses at the purge valve on, not cracked?
2. Plug off, key ON, car side terminal 1: battery voltage [EC-435]. None: connectors E108 and M15, M72 and F102, then the wire [EC-435]
3. Key OFF, battery minus off, engine computer (ECM) plug off [EC-19]. Terminal 2 to ECM 21 (GY/R, gray with red): continuity, no contact to ground or power [EC-435] [EC-426]
4. Valve: no air through it without power, air passes with 12V on terminals 1 and 2 [EC-436]. Wrong: new valve, bolt 11.0 N·m (1.1 kg-m, 8 ft-lb) [EM-17]
5. P0443, valve good: see the next parts [EC-428]
6. Clear. P0444, P0445: idle 13 seconds, read, also pending [EC-432]. P0443: warm engine, key OFF 10 seconds, idle 20 seconds [EC-424]

# [EC-437] Fault finding, part 2 of 5: Fuel vapor system (EVAP) electrical codes: purge valve P0443, P0444, P0445, vent valve P0447, P0448, tank pressure sensor P0451, P0452, P0453 — vent valve on the canister P0447, P0448: electrical tests — symptom, causes and checks

Everyday words: purge valve circuit, vent valve circuit, EVAP pressure sensor code, P0444, P0447, P0448, P0452, P0453.
- P0447: electrical fault of the valve. It normally stays open [EC-437]. P0448: valve stays closed: valve, blocked hose, pressure sensor, or canister full of water [EC-444]. Light after two trips [EC-50]
- Work under the car: on stands, never only on a jack (general advice, not from the manual)
1. Key OFF, valve unplugged. Key ON, car side plug, meter from terminal 1 to ground: battery voltage [EC-441]
2. None: connectors E106 and B2, then B43 and T1 (coupe) or B61 and T23 (roadster), E7, and the wire [EC-441]
3. Key OFF, battery minus off, ECM plug off [EC-19]. Terminal 2 to ECM 121 (LG, light green): continuity, no contact to ground or power [EC-441] [EC-440]
4. Bad: connectors T2 and B44, B1 and M12, then the wire [EC-442]

# [EC-442] Fault finding, part 3 of 5: Fuel vapor system (EVAP) electrical codes: purge valve P0443, P0444, P0445, vent valve P0447, P0448, tank pressure sensor P0451, P0452, P0453 — vent valve P0447, P0448: valve, hose and canister test, proof — symptom, causes and checks

Everyday words: purge valve circuit, vent valve circuit, EVAP pressure sensor code, P0444, P0447, P0448, P0452, P0453.
1. Rubber hose at the valve blocked by mud or a spider nest? Blow it clean [EC-442]
2. Valve out: rust inside means replace [EC-443]
3. Air must pass without power, and not with 12V on terminals 1 and 2, in less than 1 second [EC-443]. New O-ring when it goes back [EC-443]
4. P0448: canister with valve and sensor weighs 2.2 kg (4.9 lb) or more, or water runs out: replace the canister, check the hose to the body [EC-448] [EC-429]
5. P0448: test the pressure sensor as well, next part [EC-448]
6. Clear. P0447: start, wait 8 seconds, read, also pending [EC-438]
7. P0448: idle 1 minute, then three times: 3,000 to 3,500 rpm for just under 3 minutes and 5 seconds idle, read [EC-445]
- Parts, removal and torques: job sheet EVAP parts and gas cap

# [EC-450] Fault finding, part 4 of 5: Fuel vapor system (EVAP) electrical codes: purge valve P0443, P0444, P0445, vent valve P0447, P0448, tank pressure sensor P0451, P0452, P0453 — tank pressure sensor P0451, P0452, P0453: 5 volt supply and wires — symptom, causes and checks

Everyday words: purge valve circuit, vent valve circuit, EVAP pressure sensor code, P0444, P0447, P0448, P0452, P0453.
- The sensor sits on the canister. P0451: signal jumps [EC-450]. P0452: too low [EC-456]. P0453: too high [EC-466]
1. Water in the plug? Dry and repair the plug [EC-461]; the same for P0451 [EC-453]; for P0443 and P0448 the manual replaces the sensor [EC-428] [EC-448]
2. Key ON, car side plug, meter from terminal 3 to ground: about 5V [EC-461]
3. No 5V: the supply is shared with crank sensor, cam and exhaust cam sensor bank 2 (left), pedal sensor 2 and A/C pressure sensor. One shorted part or wire kills it [EC-462]. Unplug one after the other, key OFF each time, until the 5V returns (general advice, not from the manual)
4. Key OFF, battery minus off, ECM plug off [EC-19]. Continuity: terminal 3 to ECM 107 (BR, brown) [EC-453] [EC-113]
5. Terminal 1 to ECM 112 (PU, purple), terminal 2 to ECM 102 (LG, light green) [EC-463] [EC-113]
6. Bad: connectors T2 and B44, B1 and M12, then the wire [EC-463]

# [EC-464] Fault finding, part 5 of 5: Fuel vapor system (EVAP) electrical codes: purge valve P0443, P0444, P0445, vent valve P0447, P0448, tank pressure sensor P0451, P0452, P0453 — tank pressure sensor P0451, P0452, P0453: sensor test, proof — symptom, causes and checks

Everyday words: purge valve circuit, vent valve circuit, EVAP pressure sensor code, P0444, P0447, P0448, P0452, P0453.
1. Signal at ECM 102 to body ground, key ON, all plugs on: 1.8 - 4.8V [EC-464]
2. Sensor out of the canister, plug still on, hand vacuum pump at -26.7 kPa (-7.87 inHg): the voltage must fall by 2.1 to 2.5V [EC-464]. No pump: this is a shop test
3. Bad: new sensor, always a new O-ring [EC-464]
4. P0453: check the vent hose, the vent valve and the canister for water too [EC-472] [EC-473]
5. ECM was unplugged: lever fully locked [EC-19], battery on, sheet Relearns
6. Clear. P0451: start, 40 seconds idle without touching the accelerator, read [EC-451]
7. P0452, P0453: warm engine, key OFF 10 seconds, start, wait 20 seconds, read, also pending codes [EC-457]
