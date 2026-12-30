# [EC-352 to EC-355] DTC P0196 EOT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-352 to EC-355 (EC.pdf pages 352–355), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-352); On Board Diagnosis Logic (EC-352); DTC Confirmation Procedure (EC-353); Diagnostic Procedure (EC-354); Component Inspection (EC-355); Removal and Installation (EC-355).

# [EC-352] DTC P0196 EOT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The engine oil temperature sensor is used to detect the engine oil temperature. The sensor modifies a voltage signal from the ECM. The modified signal returns to the ECM as the engine oil temperature input. The sensor uses a thermistor which is sensitive to the change in temperature. The electrical resistance of the thermistor decreases as temperature increases.
[Figure SEF594K. Text in the figure: Terminal ¬; Sensor; Gasket.]
**< Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-352] DTC P0196 EOT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Engine coolant temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| −10 (14) | 4.4 | 7.0 - 11.4 |
| 20 (68) | 3.5 | 2.1 - 2.9 |
| 50 (122) | 2.2 | 0.68 - 1.00 |
| 90 (194) | 0.9 | 0.236 - 0.260 |
| 110 (230) | 0.6 | 0.143 - 0.153 |

*: This data is reference values and is measured between ECM terminal 78 (Engine oil temperature sensor) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-352] DTC P0196 EOT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P0196 is displayed with P0197 or P0198, first perform the trouble diagnosis for DTC P0197 or P0198. Refer to EC-356, "DTC P0197, P0198 EOT SENSOR" .**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0196 0196 | Engine oil temperature sensor range/performance | Rationally incorrect voltage from the sensor is sent to ECM, compared with the voltage signals from engine coolant temperature sensor and intake air temperature sensor. | • Harness or connectors (The sensor circuit is open or shorted) • Engine oil temperature sensor |

# [EC-352] DTC P0196 EOT SENSOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Engine oil temperature sensor | Exhaust valve timing control does not function. |

# [EC-353] DTC P0196 EOT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and let it idle for 5 minutes and 10 seconds.
4. Check 1st trip DTC. If 1st trip DTC is detected, go to EC-354, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to following steps.
5. Select “DATA MONITOR” mode with CONSULT-III.
6. Check that “COOLAN TEMP/S” indicates above 80°C (176°F).

(NOT THE END: step 7 and the rest are on [EC-353]. Search for them before giving this procedure.)

# [EC-353] DTC P0196 EOT SENSOR › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 6 come before this, on [EC-353].)

**If it is above 80°C (176°F), go to the following steps. If it is below 80°C (176°F), warm engine up until “COOLAN TEMP/S” indicates more than 80°C (176°F). Then go to the following steps.**
7. Turn ignition switch OFF and soak the vehicle at cool place.
8. Turn ignition switch ON.
    **NOTE:**
    **Do not turn ignition switch OFF until step 12**
9. Select “DATA MONITOR” mode with CONSULT-III.
10. Check the following.

| COOLAN TEMP/S | Below 40°C (104°F) |
|---|---|
| INT/A TEMP SE | Below 40°C (104°F) |
| Difference between “COOLAN TEMP/S” and “INT/A TEMP SE” | Within 6°C (11°F) |

    If they are within the specified range, go to following steps. If they are out of the specified range, soak the vehicle to met the above conditions. Then go to following steps.
    **NOTE:**
    • Do not turn ignition switch OFF.
• If it is supposed to need a long period of time, do not deplete the battery.
11. Start engine and let it idle for 5 minutes.
12. Check 1st trip DTC.
13. If 1st trip DTC is detected, go to EC-354, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-354] DTC P0196 EOT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-354] DTC P0196 EOT SENSOR › Diagnostic Procedure › 2. CHECK ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-355, "Component Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Replace engine oil temperature sensor.

# [EC-354] DTC P0196 EOT SENSOR › Diagnostic Procedure › 3. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . Refer to EC-357, "Wiring Diagram" .
        **>> INSPECTION END**

# [EC-355] DTC P0196 EOT SENSOR › Component Inspection › ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Check resistance between engine oil temperature sensor terminals 1 and 2 as shown in the figure.
[Figure PBIB2005E. Text in the figure: T.S..]
    **<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

| Engine coolant temperature °C (°F) | Resistance kΩ |
|---|---|
| 20 (68) | 2.1 - 2.9 |
| 50 (122) | 0.68 - 1.00 |
| 90 (194) | 0.236 - 0.260 |

2. If NG, replace engine oil temperature sensor.

# [EC-355] DTC P0196 EOT SENSOR › Removal and Installation › ENGINE OIL TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EM-26, "OIL PAN AND OIL STRAINER" .
