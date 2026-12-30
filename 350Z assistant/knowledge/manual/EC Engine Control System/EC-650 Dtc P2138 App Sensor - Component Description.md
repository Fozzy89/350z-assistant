# [EC-650 to EC-658] DTC P2138 APP SENSOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-650 to EC-658 (EC.pdf pages 650–658), parts group 18002, Revision: 2006 November. Part 1 of 2 of the topic “DTC P2138 APP SENSOR”.

In this file: Component Description (EC-650); CONSULT-III Reference Value in Data Monitor Mode (EC-650); On Board Diagnosis Logic (EC-650); DTC Confirmation Procedure (EC-651); Wiring Diagram (EC-652); Diagnostic Procedure (EC-654).

# [EC-650] DTC P2138 APP SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The accelerator pedal position sensor is installed on the upper end of the accelerator pedal assembly. The sensor detects the accelerator position and sends a signal to the ECM. Accelerator pedal position sensor has two sensors. These sensors are a kind of potentiometers which transform the accelerator pedal position into output voltage, and emit the voltage signal to the ECM. In addition, these sensors detect the opening and closing speed of the accelerator pedal and feed the voltage signals to the ECM. The ECM judges the current opening angle of the accelerator pedal from these signals and controls the throttle control motor based on these signals. Idle position of the accelerator pedal is determined by the ECM receiving the signal from the accelerator pedal position sensor. The ECM uses this signal for the engine operation such as fuel cut.
[Figure PBIB1741E. Text in the figure: Accelerator pedal position sensor; Accelerator pedal position; 6.0; sensor output voltage; Sensor 1; 4.0; 2.0; Sensor 2; Release; Depress; Accelerator pedal operation.]

# [EC-650] DTC P2138 APP SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| ACCEL SEN 1 | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | 0.5 - 1.0V |
| ACCEL SEN 1 | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully depressed | 4.0 - 4.8V |
| ACCEL SEN 2*¹ | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | 0.3 - 1.2V |
| ACCEL SEN 2*¹ | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully depressed | 3.9 - 4.8V |
| CLSD THL POS | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | ON |
| CLSD THL POS | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Slightly depressed | OFF |

*: Accelerator pedal position sensor 2 signal is converted by ECM internally. Thus, it differs from ECM terminal voltage.

# [EC-650] DTC P2138 APP SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has the one trip detection logic.**
**NOTE:**
**If DTC P2138 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

# [EC-651] DTC P2138 APP SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P2138 2138 | Accelerator pedal position sensor circuit range/performance | Rationally incorrect voltage is sent to ECM compared with the signals from APP sensor 1 and APP sensor 2. | • Harness or connector (The APP sensor 1 and 2 circuit is open or shorted.) Harness or connectors (APP sensor 2 dircuit is open or shorted.) [CKP sensor (POS) circuit is open or shorted.] [CMP sensor (PHASE) (bank 2) circuit is shorted.] [EVT control position sensor (bank 2) circuit is shorted.] (EVAP control system pressure sensor circuit is shorted.) (Refrigerant pressure sensor circuit is shorted.) • Accelerator pedal position sensor (APP sensor 1 and 2) • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) (bank 2) • Exhaust valve timing control position sensor (bank 2) • EVAP control system pressure sensor |

# [EC-651] DTC P2138 APP SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P2138 2138 | Accelerator pedal position sensor circuit range/performance | Rationally incorrect voltage is sent to ECM compared with the signals from APP sensor 1 and APP sensor 2. | • Refrigerant pressure sensor |

**FAIL-SAFE MODE**
When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.
          Engine operating condition in fail-safe mode
  The ECM controls the electric throttle control actuator in regulating the throttle opening in order for the idle position to be within +10 degrees. The ECM regulates the opening speed of the throttle valve to be slower than the normal condition. So, the acceleration will be poor.

# [EC-651] DTC P2138 APP SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 8V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for 1 second.
2. Check DTC.
3. If DTC is detected, go to EC-654, "Diagnostic Procedure" .

# [EC-651] DTC P2138 APP SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-652] DTC P2138 APP SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1674E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-APPS3-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ACCELERATOR; SENSOR 1; SENSOR 2; PEDAL; POSITION; SENSOR; E113; B/W; B/OR; R/Y; G/R; E108; 48G; 44G; 45G; 49G; 47G; 46G; M15; SB; GY; 99; 97; 100; 103; 98; 104; AVCC1-; APS1; GNDA-; AVCC2-; APS2; ECM; M71; F110; F111; AVCC2-POS; AVCC2; 46; 64; FTPRS; 107;

# [EC-652] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1674E, text continued: PDPRES; 111; R/B; W/G; BR; OR; IORI; TO EC-RP/SEN; BRI; TO EC-PRE/SE; TO EC-PHSB2,; EVCSB2; TO EC-POS; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 13; 17; 21; 25; 29; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 970; 105; 109; 113117; 121; 125; 10; 14;
[Wiring diagram TBWT1674E, text continued: 18; 22; 26; 30; 34; 38; 42; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 102; 106; 110; 114; 118; 122; 126; 11; 15; 19; 23; 27; 31; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83;

# [EC-652] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1674E, text continued: 87; 91; 95; 115; 119; 123; 127; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 44; 48; 52; 56; 60; 68; 72; 76; 80; 84; 88; 92; 96; 100104 108; 112116120; 124; 128.]

# [EC-653] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 46 | R/B | Sensor power supply [Crankshaft position sensor (POS)] | [Ignition switch: ON] | 5V |
| 64 | W/G | Sensor power supply [Camshaft position sensor (PHASE) (bank 2), Exhaust valve timing control position sensor (bank 2)] | [Ignition switch: ON] | 5V |
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.5 - 1.0V |

# [EC-653] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 3.9 - 4.7V |
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.15 - 0.60V |
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 1.95 - 2.40V |

# [EC-653] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 99 | L | Sensor power supply (Accelerator pedal position sensor 1) | [Ignition switch: ON] | 5V |
| 100 | W | Sensor ground (Accelerator pedal position sensor 1) | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |
| 104 | GY | Sensor ground (Accelerator pedal position sensor 2) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-653] DTC P2138 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 107 | BR | Sensor power supply (EVAP control system pressure sensor) | [Ignition switch: ON] | 5V |
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |

# [EC-654] DTC P2138 APP SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-655] DTC P2138 APP SENSOR › Diagnostic Procedure › 2. CHECK APP SENSOR 1 POWER  SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect accelerator pedal position (APP) sensor harness connector.
[Figure PBIB1080E. Text in the figure: Accelerator pedal; position sensor; harness connector.]
2. Turn ignition switch ON.
3. Check voltage between APP sensor terminal 6 and ground with CONSULT-III or tester.
[Figure PBIB0914E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-655] DTC P2138 APP SENSOR › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-655] DTC P2138 APP SENSOR › Diagnostic Procedure › 4. CHECK APP SENSOR 2 POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

Check voltage between APP sensor terminal 4 and ground with CONSULT-III or tester.
[Figure PBIB0915E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 5.

# [EC-656] DTC P2138 APP SENSOR › Diagnostic Procedure › 5. CHECK APP SENSOR 2 POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between APP sensor terminal 4 and ECM terminal 103. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 6.

# [EC-656] DTC P2138 APP SENSOR › Diagnostic Procedure › 6. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open between ECM and APP sensor
        >> Repair open circuit.

# [EC-656] DTC P2138 APP SENSOR › Diagnostic Procedure › 7. CHECK APP SENSOR 2 POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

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
  OK    >> GO TO 8.
  NG    >> Repair short to ground or short to power in harness or connectors.

# [EC-656] DTC P2138 APP SENSOR › Diagnostic Procedure › 8. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Crankshaft position sensor (POS) (Refer to EC-393, "Component Inspection"  .)
• Camshaft position sensor (PHASE) (bank 2) (Refer to EC-405, "Component Inspection"  .)
• Exhaust valve timing control position sensor (bank 2) (Refer to EC-539, "Component Inspection"  .)
• EVAP control system pressure sensor (Refer to EC-464, "Component Inspection"  .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION"  .)
OK or NG
  OK    >> GO TO 15.
  NG    >> Replace malfunctioning component.

# [EC-657] DTC P2138 APP SENSOR › Diagnostic Procedure › 9. CHECK APP SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between the following; APP sensor terminal 3 and ECM terminal 100. APP sensor terminal 1 and ECM terminal 104, Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 11.
  NG    >> GO TO 10.

# [EC-657] DTC P2138 APP SENSOR › Diagnostic Procedure › 10. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-657] DTC P2138 APP SENSOR › Diagnostic Procedure › 11. CHECK APP SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between the following; ECM terminal 97 and APP sensor terminal 5, ECM terminal 98 and APP sensor terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 13.
  NG    >> GO TO 12.

# [EC-657] DTC P2138 APP SENSOR › Diagnostic Procedure › 12. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-657] DTC P2138 APP SENSOR › Diagnostic Procedure › 13. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-658, "Component Inspection" . OK or NG
  OK    >> GO TO 15.
  NG    >> GO TO 14.

# [EC-658] DTC P2138 APP SENSOR › Diagnostic Procedure › 14. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning" .
3. Perform EC-77, "Throttle Valve Closed Position Learning" .
4. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-658] DTC P2138 APP SENSOR › Diagnostic Procedure › 15. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
