# [EC-633 to EC-640] DTC P2122, P2123 APP SENSOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-633 to EC-640 (EC.pdf pages 633–640), parts group 18002, Revision: 2006 November. Part 1 of 2 of the topic “DTC P2122, P2123 APP SENSOR”.

In this file: Component Description (EC-633); CONSULT-III Reference Value in Data Monitor Mode (EC-633); On Board Diagnosis Logic (EC-633); DTC Confirmation Procedure (EC-634); Wiring Diagram (EC-635); Diagnostic Procedure (EC-637); Component Inspection (EC-640).

# [EC-633] DTC P2122, P2123 APP SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The accelerator pedal position sensor is installed on the upper end of the accelerator pedal assembly. The sensor detects the accelerator position and sends a signal to the ECM. Accelerator pedal position sensor has two sensors. These sensors are a kind of potentiometers which transform the accelerator pedal position into output voltage, and emit the voltage signal to the ECM. In addition, these sensors detect the opening and closing speed of the accelerator pedal and feed the voltage signals to the ECM. The ECM judges the current opening angle of the accelerator pedal from these signals and controls the throttle control motor based on these signals. Idle position of the accelerator pedal is determined by the ECM receiving the signal from the accelerator pedal position sensor. The ECM uses this signal for the engine operation such as fuel cut.
[Figure PBIB1741E. Text in the figure: Accelerator pedal position sensor; Accelerator pedal position; 6.0; sensor output voltage; Sensor 1; 4.0; 2.0; Sensor 2; Release; Depress; Accelerator pedal operation.]

# [EC-633] DTC P2122, P2123 APP SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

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

# [EC-633] DTC P2122, P2123 APP SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**These self-diagnoses have the one trip detection logic.**
**NOTE:**
**If DTC P2122 or P2123 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P2122 2122 | Accelerator pedal position sensor 1 circuit low input | An excessively low voltage from the APP sensor 1 is sent to ECM. | • Harness or connectors (The APP sensor 1 circuit is open or shorted.) • Accelerator pedal position sensor (APP sensor 1) |
| P2123 2123 | Accelerator pedal position sensor 1 circuit high input | An excessively high voltage from the APP sensor 1 is sent to ECM. | • Harness or connectors (The APP sensor 1 circuit is open or shorted.) • Accelerator pedal position sensor (APP sensor 1) |

# [EC-633] DTC P2122, P2123 APP SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.
          Engine operating condition in fail-safe mode
  The ECM controls the electric throttle control actuator in regulating the throttle opening in order for the idle position to be within +10 degrees. The ECM regulates the opening speed of the throttle valve to be slower than the normal condition. So, the acceleration will be poor.

# [EC-634] DTC P2122, P2123 APP SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 8V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for 1 second.
2. Check DTC.
3. If DTC is detected, go to EC-637, "Diagnostic Procedure" .

# [EC-634] DTC P2122, P2123 APP SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-635] DTC P2122, P2123 APP SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1670E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-APPS1-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; PEDAL; ACCELERATOR; SENSOR 1; SENSOR 2; POSITION; SENSOR; E113; B/W; B/OR; R/Y; G/R; E108; 48G; M15; 44G; 45G; 49G; 47G; 46G; SB; GY; 100; 98; 104; AVCC1-; 99; APS1; 97; GNDA-; AVCC2-; 103; APS2; ECM; M71; REFER TO THE FOLLOWING.; 101; 105; 109; 113; 117; 121; 125;
[Wiring diagram TBWT1670E, text continued: -SUPER MULTIPLE; 102; 106; 110; 114; 118; 122; 126; JUNCTION (SMJ); 107; 1115; 119; 123; 127; H.S.; 104108112116; 120; 124; 128.]

# [EC-636] DTC P2122, P2123 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.5 - 1.0V |
| 97 | R | Accelerator pedal position sensor 1 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 3.9 - 4.7V |
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully released | 0.15 - 0.60V |

# [EC-636] DTC P2122, P2123 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 98 | SB | Accelerator pedal position sensor 2 | [Ignition switch: ON] • Engine stopped • Accelerator pedal: Fully depressed | 1.95 - 2.40V |
| 99 | L | Sensor power supply (Accelerator pedal position sensor 1) | [Ignition switch: ON] | 5V |
| 100 | W | Sensor ground (Accelerator pedal position sensor 1) | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |

# [EC-636] DTC P2122, P2123 APP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 104 | GY | Sensor ground (Accelerator pedal position sensor 2) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-637] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-638] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 2. CHECK APP SENSOR 1 POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect accelerator pedal position (APP) sensor harness connector.
[Figure PBIB1080E. Text in the figure: Accelerator pedal; position sensor; harness connector.]
2. Turn ignition switch ON.
3. Check voltage between APP sensor terminal 6 and ground with CONSULT-III or tester.
[Figure PBIB0914E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-638] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-638] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 4. CHECK APP SENSOR 1 GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between APP sensor terminal 3 and ECM terminal 100. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-638] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-639] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 6. CHECK APP SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 97 and APP sensor terminal 5. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

# [EC-639] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 7. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and APP sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-639] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 8. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-658, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 9.

# [EC-639] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 9. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning" .
3. Perform EC-77, "Throttle Valve Closed Position Learning" .
4. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-639] DTC P2122, P2123 APP SENSOR › Diagnostic Procedure › 10. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-640] DTC P2122, P2123 APP SENSOR › Component Inspection › ACCELERATOR PEDAL POSITION SENSOR — 2007 350Z service manual, Engine Control System

1. Reconnect all harness connectors disconnected.
2. Turn ignition switch ON.
3. Check voltage between ECM terminals 97 (APP sensor 1 signal), 98 (APP sensor 2 signal) and ground under the following conditions.
[Figure PBIB3582E. Text in the figure: H.S..]

| Terminal | Accelerator pedal | Voltage |
|---|---|---|
| 97 (Accelerator pedal position sensor 1) | Fully released | 0.5 - 1.0V |
| 97 (Accelerator pedal position sensor 1) | Fully depressed | 3.9 - 4.7V |
| 98 (Accelerator pedal position sensor 2) | Fully released | 0.15 - 0.60V |
| 98 (Accelerator pedal position sensor 2) | Fully depressed | 1.95 - 2.40V |

4. If NG, replace accelerator pedal assembly and go to next step.
5. Perform EC-77, "Accelerator Pedal Released Position Learning" .
6. Perform EC-77, "Throttle Valve Closed Position Learning" .
7. Perform EC-77, "Idle Air Volume Learning" .
