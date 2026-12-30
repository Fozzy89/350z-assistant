# [EC-218 to EC-222] DTC P0112, P0113 IAT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-218 to EC-222 (EC.pdf pages 218–222), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-218); On Board Diagnosis Logic (EC-218); DTC Confirmation Procedure (EC-218); Wiring Diagram (EC-219); Diagnostic Procedure (EC-220); Component Inspection (EC-222); Removal and Installation (EC-222).

# [EC-218] DTC P0112, P0113 IAT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The intake air temperature sensor is built-into mass air flow sensor (1). The sensor detects intake air temperature and transmits a signal to the ECM. The temperature sensing unit uses a thermistor which is sensitive to the change in temperature. Electrical resistance of the thermistor decreases in response to the temperature rise.
[Figure PBIA9559J.]
**NOTE:**
ECM uses only the intake air temperature sensor (bank 1) for engine control and self-diagnosis. It does not use the intake air temperature sensor (bank 2)
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-218] DTC P0112, P0113 IAT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Intake air temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| 25 (77) | 3.3 | 1.800 - 2.200 |
| 80 (176) | 1.2 | 0.283 - 0.359 |

*: This data is reference values and is measured between ECM terminal 67 (Intake air temperature sensor) (bank 1) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-218] DTC P0112, P0113 IAT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0112 0112 (Bank 1) | Intake air temperature sensor circuit low input | An excessively low voltage from the sensor is sent to ECM. | • Harness or connectors (The sensor circuit is open or shorted.) • Intake air temperature sensor |
| P0113 0113 (Bank 1) | Intake air temperature sensor circuit high input | An excessively high voltage from the sensor is sent to ECM. | • Harness or connectors (The sensor circuit is open or shorted.) • Intake air temperature sensor |

# [EC-218] DTC P0112, P0113 IAT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-220, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-219] DTC P0112, P0113 IAT SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1627E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IATSB1-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; MASS AIR; FLOW SENSOR; (BANK 1); (INTAKE'AIR; TEMPERATURE; SENSOR); F60; W/L; B/W; ■ B; TO EC-MAFSB1; 67; 68; TA1; GNDA; ECM; F111; 49; 53; 57; 61; 65; 69; 73; 77; 85; 89; 93; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 12; 34;
[Wiring diagram TBWT1627E, text continued: 51; 55; 59; 63; 71; 75; 79; 83; 87; 91; 95; H.S.; 52; 56; 60; 64; 72; 76; 80; 84; 88; 92; 96; BR.]

# [EC-220] DTC P0112, P0113 IAT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection" .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection" .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-221] DTC P0112, P0113 IAT SENSOR › Diagnostic Procedure › 2. CHECK INTAKE AIR TEMPERATURE SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect mass air flow sensor (with intake air temperature sensor) (bank 1) harness connector.
[Figure PBIB3501E.]
    1. Mass air flow sensor (with intake air 2. Mass air flow sensor (with intake air
        temperature sensor) (bank 1)    temperature sensor) (bank 2)
2. Turn ignition switch ON.
3. Check voltage between mass air flow sensor (with intake air temperature sensor) (bank 1) terminal 5 and ground with CON- SULT-III or tester.
[Figure PBIB1169E. Text in the figure: DISCONNECT; T.S.; 123456.]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

# [EC-221] DTC P0112, P0113 IAT SENSOR › Diagnostic Procedure › 3. CHECK INTAKE AIR TEMPERATURE SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between mass air flow sensor (with intake air temperature sensor) (bank 1) terminal 6 and ECM terminal 68. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-221] DTC P0112, P0113 IAT SENSOR › Diagnostic Procedure › 4. CHECK INTAKE AIR TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-222, "Component Inspection" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace mass air flow sensor (with intake air temperature sensor) (bank 1).

# [EC-221] DTC P0112, P0113 IAT SENSOR › Diagnostic Procedure › 5. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-222] DTC P0112, P0113 IAT SENSOR › Component Inspection › INTAKE AIR TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Check resistance between mass air flow sensor (with intake air temperature sensor) (bank 1) (1) terminals 5 and 6 under the following conditions.
[Figure PBIA9559J.]

| Intake air temperature °C (°F) | Resistance kΩ |
|---|---|
| 25 (77) | 1.800 - 2.200 |

2. If NG, replace mass air flow sensor (with intake air temperature sensor) (bank 1).
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-222] DTC P0112, P0113 IAT SENSOR › Removal and Installation › MASS AIR FLOW SENSOR — 2007 350Z service manual, Engine Control System

Refer to EM-15, "AIR CLEANER AND AIR DUCT" .
