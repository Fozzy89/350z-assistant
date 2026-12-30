# [EC-361 to EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-361 to EC-369 (EC.pdf pages 361–369), parts group 16119, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0222, P0223, P2132, P2133 TP SENSOR”.

In this file: Component Description (EC-361); CONSULT-III Reference Value in Data Monitor Mode (EC-361); On Board Diagnosis Logic (EC-361); DTC Confirmation Procedure (EC-362); Wiring Diagram (EC-363); Diagnostic Procedure (EC-367).

# [EC-361] DTC P0222, P0223, P2132, P2133 TP SENSOR › Component Description — 2007 350Z service manual, Engine Control System

Electric throttle control actuator consists of throttle control motor, throttle position sensor, etc. The throttle position sensor responds to the throttle valve movement. The throttle position sensor has two sensors. These sensors are a kind of potentiometers which transform the throttle valve position into output voltage, and emit the voltage signal to the ECM. In addition, these sensors detect the opening and closing speed of the throttle valve and feed the voltage signals to the ECM. The ECM judges the current opening angle of the throttle valve from these signals and the ECM controls the throttle control motor to make the throttle valve opening angle properly in response to driving condition.
[Figure PBIB0145E. Text in the figure: Throttle position sensor; 6.0; Sensor 1; 4.0; output voltage; 2.0; Seńsor 2; 135; Throttle valve opening angle (deg).]

# [EC-361] DTC P0222, P0223, P2132, P2133 TP SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| TP SEN 1-B1 TP SEN 1-B2 TP SEN 2-B1* TP SEN 2-B2* | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T), 1st (M/T) | Accelerator pedal: Fully released | More than 0.36V |
| TP SEN 1-B1 TP SEN 1-B2 TP SEN 2-B1* TP SEN 2-B2* | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T), 1st (M/T) | Accelerator pedal: Fully depressed | Less than 4.75V |

*: Throttle position sensor 2 signal is converted by ECM internally. Thus, it differs from ECM terminal voltage signal.

# [EC-361] DTC P0222, P0223, P2132, P2133 TP SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**These self-diagnoses have the one trip detection logic.**
**NOTE:**
**If DTC P0222, P0223, P2132 or P2133 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0222 0222 (Bank 1) | Throttle position sensor 1 circuit low input | An excessively low voltage from the TP sensor 1 is sent to ECM. | • Harness or connectors (TP sensor 1 circuit is open or shorted.) • Electric throttle control actuator (TP sensor 1) |
| P2132 2133 (Bank 2) | Throttle position sensor 1 circuit low input | An excessively low voltage from the TP sensor 1 is sent to ECM. | • Harness or connectors (TP sensor 1 circuit is open or shorted.) • Electric throttle control actuator (TP sensor 1) |

# [EC-361] DTC P0222, P0223, P2132, P2133 TP SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0223 0223 (Bank 1) | Throttle position sensor 1 circuit high input | An excessively high voltage from the TP sensor 1 is sent to ECM. | • Harness or connectors (TP sensor 1 circuit is open or shorted.) • Electric throttle control actuator (TP sensor 1) |
| P2133 2133 (Bank 2) | Throttle position sensor 1 circuit high input | An excessively high voltage from the TP sensor 1 is sent to ECM. | • Harness or connectors (TP sensor 1 circuit is open or shorted.) • Electric throttle control actuator (TP sensor 1) |

# [EC-361] DTC P0222, P0223, P2132, P2133 TP SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode an the MIL lights up.
          Engine operation condition in fail-safe mode
  The ECM controls the electric throttle control actuator in regulating the throttle opening in order for the idle position to be within +10 degrees. The ECM regulates the opening speed of the throttle valve to be slower than the normal condition. So, the acceleration will be poor.

# [EC-362] DTC P0222, P0223, P2132, P2133 TP SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 8V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for 1 second.
2. Check DTC.
3. If DTC is detected, go to EC-367, "Diagnostic Procedure" .

# [EC-362] DTC P0222, P0223, P2132, P2133 TP SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-363] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1641E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-TPS1B1-01; I: DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; NT; : WITH VDC SYSTEM, NAVIGATION SYSTEM OR TELEPHONE; : WITHOUT VDC SYSTEM, NAVIGATION SYSTEM AND TELEPHONE; *1; B:NT; B/W:; ELECTRIC; THROTTLE; SENSOR 1; SENSOR 2; CONTROL; ACTUATOR; (BANK 1); (THROTTLE; SENSOR); POSITION; F57; B/P; TO EC-MAIN; B/W; F103; F3; F151; E12; B113; 44; 30; 40; 34; AVCC1-; TPS-B1; TPS1-B1; GNDA-TPS-B1; TPS2-B1; ECM; F110; F152; E17; E43; B102; 13; 17;

# [EC-363] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1641E, text continued: 21; 25; 29; 33; 37; 41; 45; 10; 14; 18; 22; 26; 38; 42; 46; 43; 11; 15; 19; 23; 27; 31; 35; 39; 47; H.S.; 12; 16; 20; 24; 28; 32; 36; 48.]

# [EC-364] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 30 | Y | Throttle position sensor 1 (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | More than 0.36V |
| 30 | Y | Throttle position sensor 1 (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | Less than 4.75V |

# [EC-364] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 34 | L | Throttle position sensor 2 (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | Less than 4.75V |
| 34 | L | Throttle position sensor 2 (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | More than 0.36V |

# [EC-364] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 40 | R | Sensor ground [Throttle position sensor (bank 1)] | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 44 | B | Sensor power supply [Throttle position sensor (bank 1)] | [Ignition switch: ON] | 5V |

# [EC-365] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1642E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-TPS1B2-01; 1: DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; NT; : WITH VDC SYSTEM, NAVIGATION SYSTEM OR TELEPHONE; : WITHOUT VDC SYSTEM, NAVIGATION SYSTEM AND TELEPHONE; *1; B:NT; B/W:; ELECTRIC; THROTTLE; SENSOR 1; SENSOR 2; CONTROL; ACTUATOR; (BANK 2); (THROTTLE; SENSOR); POSITION; F65; OR/L; L/G; W/L; LY; B/P; TO EC-MAIN; B/W; F103; F3; F151; E12; B113; 43; 48; 35; AVCC1-; TPS-B2; TPS1-B2; GNDA-TPS-B2; TPS2-B2; ECM; F110; F152; E17; E43;

# [EC-365] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1642E, text continued: B102; 13; 17; 21; 25; 29; 33; 37; 41; 45; 10; 14; 18; 22; 26; 30; 34; 38; 42; 46; 11; 15; 19; 23; 27; 31; 39; 47; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 44.]

# [EC-366] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 31 | L/G | Throttle position sensor 1 (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | More than 0.36V |
| 31 | L/G | Throttle position sensor 1 (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | Less than 4.75V |

# [EC-366] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 35 | L/Y | Throttle position sensor 2 (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | Less than 4.75V |
| 35 | L/Y | Throttle position sensor 2 (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | More than 0.36V |

# [EC-366] DTC P0222, P0223, P2132, P2133 TP SENSOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 43 | OR/L | Sensor power supply [Throttle position sensor (bank 2)] | [Ignition switch: ON] | 5V |
| 48 | W/L | Sensor ground [Throttle position sensor (bank 2)] | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-367] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-368] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 2. CHECK THROTTLE POSITION SENSOR 1 POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect electric throttle control actuator harness connector.
[Figure PBIB3504E.]
  1. Electric throttle control actuator    2. Electric throttle control actuator
      (bank 1)    (bank 2)
2. Turn ignition switch ON.
3. Check voltage between electric throttle control actuator terminal 6 and ground with CONSULT-III or tester.
[Figure PBIB3471E. Text in the figure: Bank 1; Bank 2; 酒种; T.S.; 4321; 123456.]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power in harness.

# [EC-368] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 3. CHECK THROTTLE POSITION SENSOR 1 POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between electric throttle control actuator terminal 6 and ECM terminal 44 (bank 1) or 43 (bank 2). Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit.

# [EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 4. CHECK THROTTLE POSITION SENSOR 1 GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between electric throttle control actuator terminal 3 and ECM terminal 40 (bank 1) or 48 (bank 2). Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 5. CHECK THROTTLE POSITION SENSOR 1 INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 30 (bank 1) or 31 (bank 2) and electric throttle control actuator terminal 4. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 6. CHECK THROTTLE POSITION SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-369, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

# [EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 7. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace the electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-369] DTC P0222, P0223, P2132, P2133 TP SENSOR › Diagnostic Procedure › 8. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
