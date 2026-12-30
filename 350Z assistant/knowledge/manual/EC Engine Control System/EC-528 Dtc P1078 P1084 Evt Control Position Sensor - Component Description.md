# [EC-528 to EC-538] DTC P1078 P1084 EVT CONTROL POSITION SENSOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-528 to EC-538 (EC.pdf pages 528–538), parts group 23731, Revision: 2006 November. Part 1 of 2 of the topic “DTC P1078 P1084 EVT CONTROL POSITION SENSOR”.

In this file: Component Description (EC-528); CONSULT-III Reference Value in Data Monitor Mode (EC-528); On Board Diagnosis Logic (EC-528); DTC Confirmation Procedure (EC-529); Wiring Diagram (EC-530); Diagnostic Procedure (EC-534).

# [EC-528] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Component Description — 2007 350Z service manual, Engine Control System

Exhaust valve timing control position sensor detects the concave groove of the exhaust camshaft rear end. This sensor signal is used for sensing a position of the exhaust camshaft. This sensor uses a Hall IC. Based on the position of the exhaust camshaft, ECM controls exhaust valve timing control magnet retarder to optimize the shut/ open timing of exhaust valve for the driving condition.
[Figure PBIB3565E.]

# [EC-528] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | −5° - 5°CA |
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0° - 30°CA |

# [EC-528] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P1078 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

# [EC-529] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1078 1078 (Bank 1) | Exhaust valve timing control position sensor circuit | An excessively high or low voltage from the sensor is sent to ECM. | • Harness or connectors [Exhaust valve timing control position sensor (bank 1) circuit is open or shorted) • Exhaust valve timing control position sensor (bank 1) • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) (bank 1) • Accumulation of debris to the signal pick-up portion of the camshaft |

# [EC-529] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1084 1084 (Bank 2) | Exhaust valve timing control position sensor circuit | An excessively high or low voltage from the sensor is sent to ECM. | • Harness or connectors [EVT control position sensor (bank 2) circuit is shorted.] [CKP sensor (POS) circuit is shorted.] [CMP sensor (PHASE) (bank 2) circuit is open or shorted.] (APP sensor 2 circuit is shorted.) (EVAP control system pressure sensor circuit is shorted.) (Refrigerant pressure sensor circuit is shorted.) • Exhaust valve timing control position sensor (bank 2) • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) (bank 2) • Accelerator pedal position sensor • EVAP control system pressure sensor • Refrigerant pressure sensor • Accumulation of debris to the signal pick-up portion of the camshaft |

# [EC-529] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Start engine and let it idle for 10 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-534, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure WITH CONSULT-III above.

# [EC-530] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1656E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-EVCSB1-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; EXHAUST VALVE; TIMING CONTROL; POSITION; SENSOR; (BANK 1); F50; Y/G; R/Y; LG/B; TO EC-PHSB1; R/L; AVCC1; 60; E-PHASE1; 58; GNDA; 88; ECM; F111; 49; 53; 57; 61; 65; 69; 73; 77; 85; 89; 93; 50; 54; 62; 66; 70; 74; 78; 82; 86; 90; 94; 51;
[Wiring diagram TBWT1656E, text continued: 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; H.S.; 52; 56; 64; 68; 72; 76; 80; 84; 92; 96; BR.]

# [EC-531] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 58 | Y/G | Exhaust valve timing control position sensor (bank 1) | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3551E] 4.0 - 5.0V★ |
| 58 | Y/G | Exhaust valve timing control position sensor (bank 1) | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3552E] 4.0 - 5.0V★ |

# [EC-531] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 60 | R/L | Sensor power supply [Camshaft position sensor (PHASE) (bank 1), Exhaust valve timing control position sensor (bank 1), Power steering pressure sensor] | [Ignition switch: ON] | 5V |
| 88 | LG/B | Sensor ground [Exhaust valve timing control position sensor (bank 1), Exhaust valve timing control position sensor (bank 2)] | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3551E. Text in the figure: 20mSec/div; 2V/div.]
[Figure PBIB3552E. Text in the figure: 20mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-532] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1657E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-EVCSB2-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; EXHAUST VALVE; TIMING CONTROL; POSITION SENSOR; (BANK 2); F62; W/G; B/Y; LG; LG/B; TO EC-EVCSB1; R/B; TO EC-POS; TO EC-APPS2,; APPS3; BR; TO EC-PRE/SE; ORI; TO EC-RP/SEN; OR; AVCC2; 64; E-PHASE2; 62; GNDA; 88; AVCC2-; 46; 103; 107; 111; POS; APS2; FTPRS; PDPRES; ECM; M71; F110; F111; 13; 17; 21; 25;

# [EC-532] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1657E, text continued: 29; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 97 101 105; 109; 113; 117; 121; 125; 10; 14; 18; 22; 26; 30; 34; 38; 42; 50; 54; 58; 66; 70; 74; 78; 82; 86; 90; 94; 98; 102;
[Wiring diagram TBWT1657E, text continued: 106; 110; 114; 118; 122; 126; 11; 15; 19; 23; 27; 31; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 99; 115; 119; 123; 127; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 44; 48; 52;
[Wiring diagram TBWT1657E, text continued: 56; 60; 68; 72; 76; 80; 84; 92; 96; 100104 108; 8112116120; 124; 128; GY.]

# [EC-533] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 46 | R/B | Sensor power supply [Crankshaft position sensor (POS)] | [Ignition switch: ON] | 5V |
| 62 | B/Y | Exhaust valve timing control position sensor (bank 2) | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3551E] 4.0 - 5.0V★ |

# [EC-533] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 62 | B/Y | Exhaust valve timing control position sensor (bank 2) | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3552E] 4.0 - 5.0V★ |
| 64 | W/G | Sensor power supply [Camshaft position sensor (PHASE) (bank 2), Exhaust valve timing control position sensor (bank 2)] | [Ignition switch: ON] | 5V |

# [EC-533] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 88 | LG/B | Sensor ground [Exhaust valve timing control position sensor (bank 1), Exhaust valve timing control position sensor (bank 2)] | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |
| 107 | BR | Sensor power supply (EVAP control system pressure sensor) | [Ignition switch: ON] | 5V |

# [EC-533] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |

[Figure PBIB3551E. Text in the figure: 20mSec/div; 2V/div.]
[Figure PBIB3552E. Text in the figure: 20mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-534] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-535] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 2. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect exhaust valve timing control position sensor harness connector.
[Figure PBIB3518E.]
    1. Exhaust valve timing control position 2. Camshaft position sensor (PHASE) 3. Camshaft position sensor (PHASE)
        sensor (bank 1)    (bank 1)    (bank 2)
    4. Exhaust valve timing control position sensor (bank 2)
2. Turn ignition switch ON.
3. Check voltage between exhaust valve timing control position sensor terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB3312E. Text in the figure: #@酒; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 8.
  NG-1 >> P1078: Repair open circuit or short to ground or short to
          power in harness connector.
  NG-2 >> P1084: GO TO 3.

# [EC-535] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 3. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between exhaust valve timing control position sensor terminal 1 and ECM terminal 64. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit.

# [EC-536] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 4. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 46 | CKP sensor (POS) terminal 1 | EC-388 |
| 64 | CMP sensor (PHASE) (bank 2) terminal 1 | EC-399 |
| 64 | EVT control position sensor (bank 2) terminal 1 | EC-532 |
| 103 | APP sensor terminal 4 | EC-643 |
| 107 | EVAP control system pressure sensor terminal 3 | EC-458 |
| 111 | Refrigerant pressure sensor terminal 1 | EC-711 |

OK or NG
  OK    >> GO TO 5.
  NG    >> Repair short to ground or short to power in harness or connectors.

# [EC-536] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 5. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Crankshaft position sensor (POS) (Refer to EC-393, "Component Inspection"  .)
• Camshaft position sensor (PHASE) (bank 2) (Refer to EC-405, "Component Inspection"  .)
• EVAP control system pressure sensor (Refer to EC-464, "Component Inspection"  .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION"  .)
OK or NG
  OK    >> GO TO 6.
  NG    >> Replace malfunctioning component.

# [EC-536] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 6. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-648, "Component Inspection"  . OK or NG
  OK    >> GO TO 14.
  NG    >> GO TO 7.

# [EC-536] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 7. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning"  .
3. Perform EC-77, "Throttle Valve Closed Position Learning"  .
4. Perform EC-77, "Idle Air Volume Learning"  .
        **>> INSPECTION END**

# [EC-537] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 8. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between exhaust valve timing control position sensor terminal 2 and ECM terminal 88. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors..

# [EC-537] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 9. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 58 (bank 1) or 62 (bank 2) and exhaust valve timing control position sensor terminal 3. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 10.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-537] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 10. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-539, "Component Inspection" . OK or NG
  OK    >> GO TO 11.
  NG    >> Replace exhaust valve timing control position sensor.

# [EC-537] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 11. CHECK CRANKSHAFT POSITION SENSOR (POS) — 2007 350Z service manual, Engine Control System

Refer to EC-393, "Component Inspection" . OK or NG
  OK    >> GO TO 12.
  NG    >> Replace crankshaft position sensor (POS).

# [EC-537] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 12. CHECK CAMSHAFT POSITION SENSOR (PHASE) — 2007 350Z service manual, Engine Control System

Refer to EC-405, "Component Inspection" . OK or NG
  OK    >> GO TO 13.
  NG    >> Replace malfunctioning camshaft position sensor (PHASE).

# [EC-538] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 13. CHECK CAMSHAFT (EXH) — 2007 350Z service manual, Engine Control System

Check the following;
• Accumulation of debris to the signal plate of camshaft rear end
[Figure PBIB3534E.]
• Chipping signal plate of camshaft rear end
OK or NG
  OK    >> GO TO 14.
  NG    >> Remove debris and clean the signal plate of camshaft
          rear end or replace malfunctioning camshaft.

# [EC-538] DTC P1078 P1084 EVT CONTROL POSITION SENSOR › Diagnostic Procedure › 14. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
