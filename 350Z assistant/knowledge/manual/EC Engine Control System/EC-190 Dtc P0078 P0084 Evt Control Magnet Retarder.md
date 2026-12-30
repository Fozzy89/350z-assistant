# [EC-190 to EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-190 to EC-196 (EC.pdf pages 190–196), parts group 23795, Revision: 2006 November.

In this file: Component Description (EC-190); CONSULT-III Reference Value in Data Monitor Mode (EC-190); On Board Diagnosis Logic (EC-190); DTC Confirmation Procedure (EC-190); Wiring Diagram (EC-191); Diagnostic Procedure (EC-195); Component Inspection (EC-196); Removal and Installation (EC-196).

# [EC-190] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Component Description — 2007 350Z service manual, Engine Control System

Exhaust valve timing control magnet retarder (1) controls the shut/ open timing of the exhaust valve by ON/OFF pulse duty signals sent from the ECM. The longer pulse width retards valve angle. The shorter pulse width advances valve angle.
[Figure PBIB3525E. Text in the figure: oo.]

# [EC-190] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Idle | 0% - 2% |
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0% - 70% |

# [EC-190] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0078 0078 (Bank 1) | Exhaust valve timing control magnet retarder circuit | An improper voltage is sent to the ECM through exhaust valve timing control magnet retarder. | • Harness or connectors (Exhaust valve timing control magnet retarder circuit is open or shorted.) • Exhaust valve timing control magnet retarder |
| P0084 0084 (Bank 2) | Exhaust valve timing control magnet retarder circuit | An improper voltage is sent to the ECM through exhaust valve timing control magnet retarder. | • Harness or connectors (Exhaust valve timing control magnet retarder circuit is open or shorted.) • Exhaust valve timing control magnet retarder |

# [EC-190] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Start engine and let it idle for 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-195, "Diagnostic Procedure" .
**WITH GST**
Following the procedure “WITH CONSULT-III” above.

# [EC-191] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1623E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-EVCB1-01; BATTERY; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; 15A; 77; IPDM E/R; (INTELLIGENT; POWER; DISTRIBUTION; REFER TO PG-POWER.; ECM; ROOM); MODULE ENGINE; RELAY; E7; E9; 46; 18; 17; BR/Y; W/L; E10; E108; E12; 80G; F1; M15; F3; TO EC-IGNSYS; EXHAUST VALVE; TIMING CONTROL; MAGNET RETARDER; (BANK 1); F40; L/OR; 24; 125; SSOFF; VBR; C-EVC1; M71; F110; REFER TO THE FOLLOWING.; JUNCTION (SMJ);

# [EC-191] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1623E, text continued: -SUPER MULTIPLE; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 970; 105; 109; 113; 117; 121; 10; 14; 34; 39;
[Wiring diagram TBWT1623E, text continued: 38; 42; 98; 102; 106; 110; 114; 118; 122; 126; 11; 15; 35; 36; 43; 44; 100104; 99; 103; 108112; 107; 111; 115; 119; 123; 127; 12; 16; 40; 116; 120; 124; 128.]

# [EC-192] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 6 | L/OR | Exhaust valve timing control magnet retarder (bank 1) | [Engine is running] • Warm-up condition • Idle speed | BATTERY VOLTAGE (11 - 14V) |
| 6 | L/OR | Exhaust valve timing control magnet retarder (bank 1) | [Engine is running] • Warm-up condition • Around 2,500 rpm while the engine speed is rising | [Figure PBIB3542E] 7 - 12V★ |

# [EC-192] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3542E. Text in the figure: 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-193] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1624E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-EVCB2-01; BATTERY; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; 15A; 77; IPDM E/R; (INTELLIGENT; POWER; DISTRIBUTION; REFER TO PG-POWER.; ECM; ROOM); MODULE ENGINE; RELAY; E7; E9; 46; 18; 17; BR/Y; W/L; E10; E108; E12; 80G; F1; M15; F3; TO EC-IGNSYS; EXHAUST VALVE; TIMING CONTROL; MAGNET RETARDER; (BANK 2); F41; Y/R; 24; 125; SSOFF; VBR; C-EVC2; M71; F110; REFER TO THE FOLLOWING.; JUNCTION (SMJ);

# [EC-193] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1624E, text continued: -SUPER MULTIPLE; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 970; 105; 109; 113; 117; 121; 10; 14; 34; 38;
[Wiring diagram TBWT1624E, text continued: 42; 98; 102; 106; 110; 114; 118; 122; 126; 11; 15; 35; 36; 39; 43; 44; 100104; 99; 103; 4108112; 107; 111; 115; 119; 123; 127; 12; 16; 40; 116; 120; 124; 128.]

# [EC-194] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 7 | Y/R | Exhaust valve timing control magnet retarder (bank 2) | [Engine is running] • Warm-up condition • Idle speed | BATTERY VOLTAGE (11 - 14V) |
| 7 | Y/R | Exhaust valve timing control magnet retarder (bank 2) | [Engine is running] • Warm-up condition • Around 2,500 rpm while the engine speed is rising | [Figure PBIB3542E] 7 - 12V★ |

# [EC-194] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3542E. Text in the figure: 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-195] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 1. CHECK EXHAUST VALVE TIMING CONTROL MAGNET RETARDER POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect exhaust valve timing control magnet retarder harness connector.
[Figure PBIB3508E.]
    1. Exhaust valve timing control magnet 2. Intake valve timing control solenoid 3. Intake valve timing control solenoid
        retarder (bank 1) harness connector    valve (bank 1) harness connector    valve (bank 2) harness connector
    4. Exhaust valve timing control magnet retarder (bank 2) harness connector
3. Turn ignition switch ON.
4. Check voltage between exhaust valve timing control magnet retarder terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB3468E. Text in the figure: T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-195] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• Harness for open or short between exhaust valve timing control magnet retarder and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-195] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 3. CHECK EXHAUST VALVE TIMING CONTROLMAGNET RETARDER OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Checking harness continuity between exhaust valve timing control magnet retarder terminal 2 and ECM terminal 6 (bank 1), 7 (bank 2). Refer to Wiring Diagram
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 4. CHECK EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

Refer to EC-196, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 5. REPLACE EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

1. Replace malfunctioning exhaust valve timing control magnet retarder.
2. Perform EC-76, "Exhaust Valve Timing Control Learning" .
        **>> INSPECTION END**

# [EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Component Inspection › EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

1. Disconnect exhaust valve timing control magnet retarder harness connector.
2. Check resistance between exhaust valve timing control magnet retarder terminals 1and 2.
[Figure PBIB3468E. Text in the figure: T.S..]
        **Resistance: 9.0 - 11.0Ω [at 20°C (68°F)]**
3. If NG, replace exhaust valve timing control magnet retarder and go to the next step.
4. Perform EC-76, "Exhaust Valve Timing Control Learning" .

# [EC-196] DTC P0078 P0084 EVT CONTROL MAGNET RETARDER › Removal and Installation › EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

Refer to EM-44, "FRONT TIMING CHAIN CASE" .
