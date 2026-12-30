# [EC-394 to EC-404] DTC P0340, P0345 CMP SENSOR (PHASE) — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-394 to EC-404 (EC.pdf pages 394–404), parts group 23731, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0340, P0345 CMP SENSOR (PHASE)”.

In this file: Component Description (EC-394); CONSULT-III Reference Value in Data Monitor Mode (EC-394); On Board Diagnosis Logic (EC-394); DTC Confirmation Procedure (EC-396); Wiring Diagram (EC-397); Diagnostic Procedure (EC-400).

# [EC-394] DTC P0340, P0345 CMP SENSOR (PHASE) › Component Description — 2007 350Z service manual, Engine Control System

The camshaft position sensor (PHASE) senses the retraction of camshaft (INT) to identify a particular cylinder. The camshaft position sensor (PHASE) senses the piston position. When the crankshaft position sensor (POS) system becomes inoperative, the camshaft position sensor (PHASE) provides various controls of engine parts instead, utilizing timing of cylinder identification signals. The sensor consists of a permanent magnet and Hall IC. When engine is running, the high and low parts of the teeth cause the gap with the sensor to change. The changing gap causes the magnetic field near the sensor to change. Due to the changing magnetic field, the voltage from the sensor changes. ECM receives the signals as shown in the figure.
[Figure PBIB3565E.]
[Figure PBIB3572E. Text in the figure: 720°; Crankshaft angle; Camshaft position; sensor (PHASE); (bank 1); (bank 2); Crankshaft position; sensor (POS); NOTE: Camshaft position sensor (PHASE) signal timing varies with intake valve timing control..]

Everyday words: cam sensor test.

# [EC-394] DTC P0340, P0345 CMP SENSOR (PHASE) › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| ENG SPEED | • Run engine and compare CONSULT-III value with the tachometer indication. | Almost the same speed as the tachometer indication. |

Everyday words: cam sensor test.

# [EC-394] DTC P0340, P0345 CMP SENSOR (PHASE) › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P0340 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

Everyday words: cam sensor test.

# [EC-395] DTC P0340, P0345 CMP SENSOR (PHASE) › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0340 0340 (Bank 1) | Camshaft position sensor (PHASE) circuit | • The cylinder No. signal is not sent to ECM for the first few seconds during engine cranking. • The cylinder No. signal is not sent to ECM during engine running. • The cylinder No. signal is not in the normal pattern during engine running. | • Harness or connectors [CMP sensor (PHASE) (bank 1) circuit is open or shorted.] • Camshaft position sensor (PHASE) (bank 1) • Camshaft (INT) • Starter motor (Refer to SC-8, "START- ING SYSTEM" .) • Starting system circuit (Refer to SC-8, "STARTING SYSTEM" .) • Dead (Weak) battery |

# [EC-395] DTC P0340, P0345 CMP SENSOR (PHASE) › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0345 0345 (Bank 2) | Camshaft position sensor (PHASE) circuit | • The cylinder No. signal is not sent to ECM for the first few seconds during engine cranking. • The cylinder No. signal is not sent to ECM during engine running. • The cylinder No. signal is not in the normal pattern during engine running. | • Harness or connectors [CMP sensor (PHASE) (bank 2) circuit is open or shorted.] [CKP sensor (POS) circuit is shorted.] [EVT control position sensor (bank 2) circuit is shorted.] (APP sensor 2 circuit is shorted.) (EVAP control system pressure sensor circuit is shorted.) (Refrigerant pressure sensor circuit is shorted.) • Camshaft position sensor |

# [EC-395] DTC P0340, P0345 CMP SENSOR (PHASE) › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0345 0345 (Bank 2) | Camshaft position sensor (PHASE) circuit |  | (PHASE) (bank 2) • Crankshaft position sensor (POS) • Exhaust valve timing control position sensor (bank 2) • Accelerator pedal position sensor • EVAP control system pressure sensor • Refrigerant pressure sensor • Camshaft (INT) • Starter motor (Refer to SC-8, "START- ING SYSTEM" .) • Starting system circuit (Refer to SC-8, "STARTING SYSTEM" .) • Dead |
| P0345 0345 (Bank 2) | Camshaft position sensor (PHASE) circuit |  | (Weak) battery |

# [EC-396] DTC P0340, P0345 CMP SENSOR (PHASE) › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 10.5V with ignition switch ON.**
**WITH CONSULT-III**
1. Crank engine for at least 2 seconds and run it for at least 5 seconds at idle speed.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-400, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to next step.
4. Maintaining engine speed at more than 800 rpm for at least 5 seconds.
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-400, "Diagnostic Procedure" .

Everyday words: cam sensor test.

# [EC-396] DTC P0340, P0345 CMP SENSOR (PHASE) › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

Everyday words: cam sensor test.

# [EC-397] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1646E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PHSB1-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; CAMSHAFT; POSITION; SENSOR; (PHASE) (BANK 1); F51; R/L; BR/Y; P/L; AVCC1; 60; PHASE1; 59; GNDA; 96; ECM; F111; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 32; 51;
[Wiring diagram TBWT1646E, text continued: 55; 63; 67; 71; 75; 79; 83; 87; 91; 95; H.S.; 52; 56; 64; 68; 72; 76; 80; 84; 88; 92; BR.]

Everyday words: cam sensor test.

# [EC-398] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 59 | BR/Y | Camshaft position sensor (PHASE) (bank 1) | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3553E] 3.0 - 5.0V★ |
| 59 | BR/Y | Camshaft position sensor (PHASE) (bank 1) | [Engine is running] • Engine speed: 2,000 rpm | [Figure PBIB3554E] 3.0 - 5.0V★ |

# [EC-398] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 60 | R/L | Sensor power supply [Camshaft position sensor (PHASE) (bank 1), Exhaust valve timing control position sensor (bank 1), Power steering pressure sensor] | [Ignition switch: ON] | 5V |
| 96 | P/L | Sensor ground [Camshaft position sensor (PHASE) (bank 1), Power steering pressure sensor] | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3553E. Text in the figure: 20mSec/div; 2V/div.]
[Figure PBIB3554E. Text in the figure: 20mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-399] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1647E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PHSB2-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; CAMSHAFT; POSITION; SENSOR; (PHASE) (BANK 2); F63; B/P; W/G; SB; R/B; TO EC-POS; TO EC-APPS2,; APPS3; BR; TO EC-PRE/SE; ORI; TO EC-RP/SEN; OR; AVCC2; 64; PHASE2; 63; GNDA-; 92; AVCC2-; 46; 103; 107; 111; POS; APS2; FTPRS; PDPRES; ECM; M71; F110; F111; 13; 17; 21; 25; 29; 33;

Everyday words: cam sensor test.

# [EC-399] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1647E, text continued: 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 97 101 105; 109; 113117; 121; 125; 10; 14; 18; 22; 26; 30; 34; 38; 42; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 98; 102; 106; 110;
[Wiring diagram TBWT1647E, text continued: 114; 118; 122; 126; 11; 15; 19; 23; 27; 31; 35; 39; 43; 47; 51; 55; 59; 67; 71; 75; 79; 83; 87; 91; 95; 99; 115; 119; 123; 127; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 44; 48; 52; 56; 60; 68;
[Wiring diagram TBWT1647E, text continued: 72; 76; 80; 84; 88; 96; 100104 108; 112116120; 124; 128; GY.]

# [EC-400] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 46 | R/B | Sensor power supply [Crankshaft position sensor (POS)] | [Ignition switch: ON] | 5V |
| 63 | SB | Camshaft position sensor (PHASE) (bank 2) | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3553E] 3.0 - 5.0V★ |

# [EC-400] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 63 | SB | Camshaft position sensor (PHASE) (bank 2) | [Engine is running] • Engine speed: 2,000 rpm | [Figure PBIB3554E] 1.0 - 4.0V★ |
| 64 | W/G | Sensor power supply [Camshaft position sensor (PHASE) (bank 2), Exhaust valve timing control position sensor (bank 2)] | [Ignition switch: ON] | 5V |

# [EC-400] DTC P0340, P0345 CMP SENSOR (PHASE) › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 92 | B/P | Sensor ground [Camshaft position sensor (PHASE) (bank 2)] | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |
| 107 | BR | Sensor power supply (EVAP control system pressure sensor) | [Ignition switch: ON] | 5V |
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |

[Figure PBIB3553E. Text in the figure: 20mSec/div; 2V/div.]
[Figure PBIB3554E. Text in the figure: 20mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-400] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 1. CHECK STARTING SYSTEM — 2007 350Z service manual, Engine Control System

Turn ignition switch to START position.
        **Does the engine turn over? Does the starter motor operate?**
Yes or No
  Yes    >> GO TO 2.
  No    >> Check starting system. (Refer to SC-8, "STARTING SYSTEM" .)

Everyday words: cam sensor test.

# [EC-401] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 2. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace ground connections.

Everyday words: cam sensor test.

# [EC-402] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 3. CHECK CAMSHAFT POSITION (CMP) SENSOR (PHASE) POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect camshaft position (CMP) sensor (PHASE) harness connector.
[Figure PBIB3518E.]
  1. Exhaust valve timing control position 2. Camshaft position sensor (PHASE) 3. Camshaft position sensor (PHASE)
      sensor (bank 1)    (bank 1)    (bank 2)
  4. Exhaust valve timing control position sensor (bank 2)
2. Turn ignition switch ON.
3. Check voltage between CMP sensor (PHASE) terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB3312E. Text in the figure: #@酒; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 9.
  NG-1 >> P0340: Repair open circuit or short to ground or short to
          power in harness or connectors.
  NG-2 >> P0345: GO TO 4.

Everyday words: cam sensor test.

# [EC-402] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 4. CHECK CMP SENSOR (PHASE) POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between CMP sensor (PHASE) terminal 1 and ECM terminal  64. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair open circuit.

Everyday words: cam sensor test.

# [EC-403] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 5. CHECK CMP SENSOR (PHASE) POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 46 | CKP sensor (POS) terminal 1 | EC-388 |
| 64 | CMP sensor (PHASE) (bank 2) terminal 1 | EC-399 |
| 64 | EVT control position sensor (bank 2) terminal 1 | EC-532 |
| 103 | APP sensor terminal 4 | EC-643 |
| 107 | EVAP control system pressure sensor terminal 3 | EC-458 |
| 111 | Refrigerant pressure sensor 1 | EC-711 |

OK or NG
  OK    >> GO TO 6.
  NG    >> Repair short to ground or short to power in harness or connectors.

Everyday words: cam sensor test.

# [EC-403] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 6. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Crankshaft position sensor (POS) (Refer to EC-393, "Component Inspection" .)
• Exhaust valve timing control position sensor (bank 2) (Refer to EC-539, "Component Inspection" .)
• EVAP control system pressure sensor (Refer to EC-464, "Component Inspection" .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION"  .)
OK or NG
  OK    >> GO TO 7.
  NG    >> Replace malfunctioning component.

Everyday words: cam sensor test.

# [EC-403] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 7. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-648, "Component Inspection"  . OK or NG
  OK    >> GO TO 15.
  NG    >> GO TO 8.

Everyday words: cam sensor test.

# [EC-403] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 8. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning"  .
3. Perform EC-77, "Throttle Valve Closed Position Learning"  .
4. Perform EC-77, "Idle Air Volume Learning"  .
        **>> INSPECTION END**

Everyday words: cam sensor test.

# [EC-403] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 9. CHECK CMP SENSOR (PHASE) GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between ECM terminal 92 (bank 2) or 96 (bank 1) and CMP sensor (PHASE) terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground short to power.
OK or NG
  OK    >> GO TO 10.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: cam sensor test.

# [EC-404] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 10. CHECK CMP SENSOR (PHASE) INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Check harness continuity between ECM terminal 59 (bank 1) or 63 (bank 2) and CMP sensor (PHASE) terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 11.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Note: “terminal 2” is a misprint here. The signal wire is sensor terminal 3 (wiring diagram EC-397 and EC-399); terminal 2 is the ground wire.

Everyday words: cam sensor test.

# [EC-404] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 11. CHECK CAMSHAFT POSITION SENSOR (PHASE) — 2007 350Z service manual, Engine Control System

Refer to EC-405, "Component Inspection" . OK or NG
  OK    >> GO TO 12.
  NG    >> Replace malfunctioning CMP sensor (PHASE).

Everyday words: cam sensor test.

# [EC-404] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 12. CHECK CAMSHAFT (INT) — 2007 350Z service manual, Engine Control System

Check the following.
• Accumulation of debris to the signal plate of camshaft rear end
[Figure PBIB3533E.]
• Chipping signal plate of camshaft rear end
OK or NG
  OK    >> GO TO 13.
  NG    >> Remove debris and clean the signal plate of camshaft
          rear end or replace camshaft.

Everyday words: cam sensor test.

# [EC-404] DTC P0340, P0345 CMP SENSOR (PHASE) › Diagnostic Procedure › 13. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

Everyday words: cam sensor test.
