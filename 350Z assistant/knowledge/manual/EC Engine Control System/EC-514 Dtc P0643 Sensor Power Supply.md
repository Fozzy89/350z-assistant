# [EC-514 to EC-519] DTC P0643 SENSOR POWER SUPPLY — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-514 to EC-519 (EC.pdf pages 514–519), parts group 18919, Revision: 2006 November.

In this file: On Board Diagnosis Logic (EC-514); DTC Confirmation Procedure (EC-514); Wiring Diagram (EC-515); Diagnostic Procedure (EC-517).

# [EC-514] DTC P0643 SENSOR POWER SUPPLY › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0643 0643 | Sensor power supply circuit short | ECM detects a voltage of power source for sensor is excessively low or high. | • Harness or connectors (APP sensor 1 circuit is shorted.) (TP sensor circuit is shorted.) [CMP sensor (PHASE) (bank 1) circuit is shorted.] [EVT control position sensor (bank 1) circuit is shorted.] (PSP sensor circuit is shorted.) • Accelerator pedal position sensor • Throttle position sensor • Camshaft position sensor (PHASE) (bank 1) • Exhaust valve timing control position sensor (bank 1) • Power steering pressure sensor |

# [EC-514] DTC P0643 SENSOR POWER SUPPLY › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.
          Engine operation condition in fail-safe mode
  ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring.

# [EC-514] DTC P0643 SENSOR POWER SUPPLY › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 8V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for 1 second.
2. Check DTC.
3. If DTC is detected, go to EC-517, "Diagnostic Procedure" .

# [EC-514] DTC P0643 SENSOR POWER SUPPLY › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-515] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1653E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-SEN/PW-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ACCELERATOR; PEDAL; SENSOR 1; SENSOR 2; POSITION; SENSOR; 13; B/W; B/OR; R/Y; G/R; E108; 48G; 44G; 45G; 49G; 47G; 46G; M15; SB; GY; OR/L; TO EC-TPS1B2,; TPS2B2, TPS3B2; TO EC-TPS1B1,; TPS2B1, TPS3B1; TO EC-PHSB1,; R/L; PS/SEN, EVCŚB1; 99; 97; 100; 103; 98; 104; 43; 44; 60; AVCC1-; APS1; GNDA-; AVCC2-;

# [EC-515] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1653E, text continued: APS2; AVCC1; TPS-B2; TPS-B1; ECM; M71; F110; F111; REFER TO THE FOLLOWING.; E113; JUNCTION (SMJ); -SUPER MULTIPLE; 17; 21; 25; 29; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 710; 105; 109; 113; 117; 121; 125; 10; 14; 18; 22; 26; 30;
[Wiring diagram TBWT1653E, text continued: 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 102; 106; 110; 114; 118; 122; 126; 11; 15; 19; 23; 27; 31; 35; 39; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 107;

# [EC-515] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1653E, text continued: 111; 115; 119; 123; 127; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 48; 52; 56; 64; 68; 72; 76; 80; 84; 88; 92; 96; BR; 100104; 108; 112; 116; 120; 124; 128.]

# [EC-516] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 43 | OR/L | Sensor power supply [Throttle position sensor (bank 2)] | [Ignition switch: ON] | 5V |
| 44 | B | Sensor power supply [Throttle position sensor (bank 1)] | [Ignition switch: ON] | 5V |
| 60 | R/L | Sensor power supply [Camshaft position sensor (PHASE) (bank 1), Exhaust valve timing control position sensor (bank 1), Power steering pressure sensor] | [Ignition switch: ON] | 5V |

# [EC-516] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.5 - 1.0V |
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 3.9 - 4.7V |
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.15 - 0.60V |

# [EC-516] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 1.95 - 2.40V |
| 99 | L | Sensor power supply (Accelerator pedal position sensor 1) | [Ignition switch: ON] | 5V |
| 100 | W | Sensor ground (Accelerator pedal position sensor 1) | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |

# [EC-516] DTC P0643 SENSOR POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 104 | GY | Sensor ground (Accelerator pedal position sensor 2) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-517] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-518] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 2. CHECK ACCELERATOR PEDAL POSITION SENSOR 1 POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect accelerator pedal position (APP) sensor harness connector.
[Figure PBIB1080E. Text in the figure: Accelerator pedal; position sensor; harness connector.]
2. Turn ignition switch ON.
3. Check voltage between APP sensor terminal 6 and ground with CONSULT-III or tester.
[Figure PBIB0914E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 3.

# [EC-518] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 3. CHECK SENSOR POWER SUPPLY CIRCUITS — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 43 | Electric throttle control actuator (bank 2) terminal 6 | EC-365 |
| 44 | Electric throttle control actuator (bank 1) terminal 6 | EC-363 |
| 60 | CMP sensor (PHASE) (bank 1) terminal 1 | EC-397 |
| 60 | EVT control position sensor (bank 1) terminal 1 | EC-530 |
| 60 | PSP sensor terminal 1 | EC-503 |
| 99 | APP sensor terminal 6 | EC-515 |

OK or NG
  OK    >> GO TO 4.
  NG    >> Repair short to ground or short to power in harness or connectors.

# [EC-518] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 4. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Camshaft position senosr (PHASE) (bank 1) (Refer to EC-405, "Component Inspection" .)
• Exhaust valve timing control position sensor (bank 1) (Refer to EC-539, "Component Inspection" .)
• Power steering pressure sensor (Refer to EC-507, "Component Inspection" .)
OK or NG
  OK    >> GO TO 5.
  NG    >> Replace malfunctioning component.

# [EC-519] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 5. CHECK TP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-369, "Component Inspection" . OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 6.

# [EC-519] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 6. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace malfunctioning electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-519] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 7. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-640, "Component Inspection" . OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 8.

# [EC-519] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 8. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning" .
3. Perform EC-77, "Throttle Valve Closed Position Learning" .
4. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-519] DTC P0643 SENSOR POWER SUPPLY › Diagnostic Procedure › 9. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
