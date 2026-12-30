# [EC-223 to EC-228] DTC P0117, P0118 ECT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-223 to EC-228 (EC.pdf pages 223–228), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-223); On Board Diagnosis Logic (EC-223); DTC Confirmation Procedure (EC-224); Wiring Diagram (EC-225); Diagnostic Procedure (EC-226); Component Inspection (EC-228); Removal and Installation (EC-228).

# [EC-223] DTC P0117, P0118 ECT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The engine coolant temperature (ECT) sensor is used to detect the engine coolant temperature. The sensor modifies a voltage signal from the ECM. The modified signal returns to the ECM as the engine coolant temperature input. The sensor uses a thermistor which is sensitive to the change in temperature. The electrical resistance of the thermistor decreases as temperature increases.
[Figure SEF594K. Text in the figure: Terminal ¬; Sensor; Gasket.]
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

Everyday words: coolant temp sensor resistance.

# [EC-223] DTC P0117, P0118 ECT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Engine coolant temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| −10 (14) | 4.4 | 7.0 - 11.4 |
| 20 (68) | 3.5 | 2.37 - 2.63 |
| 50 (122) | 2.2 | 0.68 - 1.00 |
| 90 (194) | 0.9 | 0.236 - 0.260 |

*: This data is reference values and is measured between ECM terminal 71 (Engine coolant temperature sensor) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-223] DTC P0117, P0118 ECT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**These self-diagnoses have the one trip detection logic.**

| DTC No. | Trouble Diagnosis Name | DTC Detecting Condition | Possible Cause |
|---|---|---|---|
| P0117 0117 | Engine coolant temperature sensor circuit low input | An excessively low voltage from the sensor is sent to ECM. | • Harness or connectors (The sensor circuit is open or shorted.) • Engine coolant temperature sensor |
| P0118 0118 | Engine coolant temperature sensor circuit high input | An excessively high voltage from the sensor is sent to ECM. | • Harness or connectors (The sensor circuit is open or shorted.) • Engine coolant temperature sensor |

Everyday words: coolant temp sensor resistance.

# [EC-223] DTC P0117, P0118 ECT SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode and the MIL lights up.

| Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|
| Engine coolant temperature sensor circuit | Engine coolant temperature will be determined by ECM based on the time after turning ignition switch ON or START. CONSULT-III displays the engine coolant temperature decided by ECM. |  |
| Engine coolant temperature sensor circuit | Condition | Engine coolant temperature decided (CONSULT-III display) |
| Engine coolant temperature sensor circuit | Just as ignition switch is turned ON or START | 40°C (104°F) |
| Engine coolant temperature sensor circuit | More than approx. 4 minutes after ignition ON or START | 80°C (176°F) |
| Engine coolant temperature sensor circuit | Except as shown above | 40 - 80°C (104 - 176°F) (Depends on the time) |

Everyday words: coolant temp sensor resistance.

# [EC-223] DTC P0117, P0118 ECT SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE (continued) — 2007 350Z service manual, Engine Control System

When the fail-safe system for engine coolant temperature sensor is activated, the cooling fan operates while engine is running.

# [EC-224] DTC P0117, P0118 ECT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 5 seconds.
2. Check DTC.
3. If DTC is detected, go to EC-226, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

Everyday words: coolant temp sensor resistance.

# [EC-225] DTC P0117, P0118 ECT SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1629E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ECTS-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ENGINE COOLANT; TEMPERATURE; SENSOR; F13; Y/B; 84; TW; GNDA; ECM; F111; 49; 53; 57; 65; 69; 73; 77; 81; 85; 89; 93; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 51; 55; 59; 63; 67; 71; 75; 79; 83;
[Wiring diagram TBWT1629E, text continued: 87; 91; 95; H.S.; GY; 52; 56; 60; 64; 68; 72; 76; 80; 88; 92; 96; BR.]

Everyday words: coolant temp sensor resistance.

# [EC-226] DTC P0117, P0118 ECT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

Everyday words: coolant temp sensor resistance.

# [EC-227] DTC P0117, P0118 ECT SENSOR › Diagnostic Procedure › 2. CHECK ENGINE COOLANT TEMPERATURE SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect engine coolant temperature sensor harness connector (1).
[Figure PBIB3503E. Text in the figure: Nリと.]
          [white arrow] : Vehicle front
2. Turn ignition switch ON.
3. Check voltage between engine coolant temperature sensor terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0080E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

Everyday words: coolant temp sensor resistance.

# [EC-227] DTC P0117, P0118 ECT SENSOR › Diagnostic Procedure › 3. CHECK ENGINE COOLANT TEMPERATURE SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ENGINE COOLANT TEMPERATURE sensor terminal 2 and ECM terminal 84. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: coolant temp sensor resistance.

# [EC-227] DTC P0117, P0118 ECT SENSOR › Diagnostic Procedure › 4. CHECK ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-228, "Component Inspection" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace engine coolant temperature sensor.

Everyday words: coolant temp sensor resistance.

# [EC-227] DTC P0117, P0118 ECT SENSOR › Diagnostic Procedure › 5. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

Everyday words: coolant temp sensor resistance.

# [EC-228] DTC P0117, P0118 ECT SENSOR › Component Inspection › ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Check resistance between engine coolant temperature sensor terminals 1 and 2 as shown in the figure.
[Figure PBIB2005E. Text in the figure: T.S..]
    **<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

| Engine coolant temperature °C (°F) | Resistance kΩ |
|---|---|
| 20 (68) | 2.37 - 2.63 |
| 50 (122) | 0.68 - 1.00 |
| 90 (194) | 0.236 - 0.260 |

2. If NG, replace engine coolant temperature sensor.

Everyday words: coolant temp sensor resistance.

# [EC-228] DTC P0117, P0118 ECT SENSOR › Removal and Installation › ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to CO-28, "WATER OUTLET AND WATER PIPING" .

Everyday words: coolant temp sensor resistance.
