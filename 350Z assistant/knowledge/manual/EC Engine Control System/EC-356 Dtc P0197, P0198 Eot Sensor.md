# [EC-356 to EC-360] DTC P0197, P0198 EOT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-356 to EC-360 (EC.pdf pages 356–360), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-356); On Board Diagnosis Logic (EC-356); DTC Confirmation Procedure (EC-356); Wiring Diagram (EC-357); Diagnostic Procedure (EC-358); Component Inspection (EC-360); Removal and Installation (EC-360).

# [EC-356] DTC P0197, P0198 EOT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The engine oil temperature sensor is used to detect the engine oil temperature. The sensor modifies a voltage signal from the ECM. The modified signal returns to the ECM as the engine oil temperature input. The sensor uses a thermistor which is sensitive to the change in temperature. The electrical resistance of the thermistor decreases as temperature increases.
[Figure SEF594K. Text in the figure: Terminal ¬; Sensor; Gasket.]
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-356] DTC P0197, P0198 EOT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Engine coolant temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| –10 (14) | 4.4 | 7.0 - 11.4 |
| 20 (68) | 3.5 | 2.1 - 2.9 |
| 50 (122) | 2.2 | 0.68 - 1.00 |
| 90 (194) | 0.9 | 0.236 - 0.260 |
| 110 (230) | 0.6 | 0.143 - 0.153 |

*: This data is reference value and is measured between ECM terminal 78 (Engine oil temperature sensor) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-356] DTC P0197, P0198 EOT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**These self-diagnoses have the one trip detection logic.**

| DTC No. | Trouble Diagnosis Name | DTC Detecting Condition | Possible Cause |
|---|---|---|---|
| P0197 0197 | Engine oil temperature sensor circuit low input | An excessively low voltage from the sensor is sent to ECM. | • Harness or connectors (Engine coolant temperature sensor circuit is open or shorted.) • Engine oil temperature sensor |
| P0198 0198 | Engine oil temperature sensor circuit high input | An excessively high voltage from the sensor is sent to ECM. | • Harness or connectors (Engine coolant temperature sensor circuit is open or shorted.) • Engine oil temperature sensor |

# [EC-356] DTC P0197, P0198 EOT SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Engine oil temperature sensor | Exhaust valve timing control does not function. |

# [EC-356] DTC P0197, P0198 EOT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
1. Start engine and wait at least 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-358, "Diagnostic Procedure" .

# [EC-357] DTC P0197, P0198 EOT SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1684E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-EOTS-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ENGINE OIL; TEMPERATURE; SENSOR; F59; G/W; G/OR; TO EC-ECTS; 78; 84; TO1; GNDA; ECM; F111; 49; 53; 57; 65; 69; 73; 77; 81; 85; 89; 93; 50; 54; 58; 62; 66; 70; 74; 82; 86; 90; 94; 51; 55; 59; 63; 67; 71; 75;
[Wiring diagram TBWT1684E, text continued: 79; 83; 87; 91; 95; H.S.; GY; 52; 56; 60; 64; 68; 72; 76; 80; 88; 92; 96; BR.]

# [EC-358] DTC P0197, P0198 EOT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-359] DTC P0197, P0198 EOT SENSOR › Diagnostic Procedure › 2. CHECK EOT SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect engine oil temperature (EOT) sensor (1) harness connector.
[Figure PBIB3562E. Text in the figure: TAAAA.]
          [white arrow] : Vehicle front
2. Turn ignition switch ON.
3. Check voltage between EOT sensor terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0080E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

# [EC-359] DTC P0197, P0198 EOT SENSOR › Diagnostic Procedure › 3. CHECK EOT SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 84 and ECT sensor terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-359] DTC P0197, P0198 EOT SENSOR › Diagnostic Procedure › 4. CHECK ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-360, "Component Inspection" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace engine oil temperature sensor.

# [EC-359] DTC P0197, P0198 EOT SENSOR › Diagnostic Procedure › 5. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-360] DTC P0197, P0198 EOT SENSOR › Component Inspection › ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Check resistance between engine oil temperature sensor terminals 1 and 2 as shown in the figure.
[Figure PBIB2005E. Text in the figure: T.S..]
    **<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

| Temperature °C (°F) | Resistance kΩ |
|---|---|
| 20 (68) | 2.1 - 2.9 |
| 50 (122) | 0.68 - 1.00 |
| 90 (194) | 0.236 - 0.260 |

2. If NG, replace engine oil temperature sensor.

# [EC-360] DTC P0197, P0198 EOT SENSOR › Removal and Installation › ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EM-26, "OIL PAN AND OIL STRAINER" .
