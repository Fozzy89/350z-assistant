# [EC-243 to EC-245] DTC P0127 IAT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-243 to EC-245 (EC.pdf pages 243–245), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-243); On Board Diagnosis Logic (EC-243); DTC Confirmation Procedure (EC-243); Diagnostic Procedure (EC-244); Component Inspection (EC-245); Removal and Installation (EC-245).

# [EC-243] DTC P0127 IAT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The intake air temperature sensor (1) is built into mass air flow sensor. The sensor detects intake air temperature and transmits a signal to the ECM. The temperature sensing unit uses a thermistor which is sensitive to the change in temperature. Electrical resistance of the thermistor decreases in response to the temperature rise.
[Figure PBIA9559J.]
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-243] DTC P0127 IAT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Intake air temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| 25 (77) | 3.3 | 1.800 - 2.200 |
| 80 (176) | 1.2 | 0.283 - 0.359 |

*: This data is reference values and is measured between ECM terminal 67 [Intake air temperature sensor (bank 1)] and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-243] DTC P0127 IAT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0127 0127 | Intake air temperature too high | Rationally incorrect voltage from the sensor is sent to ECM, compared with the voltage signal from engine coolant temperature sensor. | • Harness or connectors (The sensor circuit is open or shorted) • Intake air temperature sensor |

# [EC-243] DTC P0127 IAT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**CAUTION:**
**Always drive vehicle at a safe speed. TESTING CONDITION: This test may be conducted with the drive wheels lifted in the shop or by driving the vehicle. If a road test is expected to be easier, it is unnecessary to lift the vehicle.**

# [EC-243] DTC P0127 IAT SENSOR › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Wait until engine coolant temperature is less than 90°C (194°F)
a. Turn ignition switch ON.
b. Select “DATA MONITOR” mode with CONSULT-III.
c. Check the engine coolant temperature.
d. If the engine coolant temperature is not less than 90°C (194°F), turn ignition switch OFF and cool down engine.
    **NOTE:**
    **Perform the following steps before engine coolant temperature is above 90°C (194°F).**
2. Turn ignition switch ON.
3. Select “DATA MONITOR” mode with CONSULT-III.

(NOT THE END: step 4 and the rest are on [EC-244]. Search for them before giving this procedure.)

# [EC-244] DTC P0127 IAT SENSOR › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 3 come before this, on [EC-243].)

4. Start engine.
5. Hold vehicle speed at more than 70 km/h (43 MPH) for 100 consecutive seconds.
6. Check 1st trip DTC.
7. If 1st trip DTC is detected, go to EC-244, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-244] DTC P0127 IAT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-244] DTC P0127 IAT SENSOR › Diagnostic Procedure › 2. CHECK INTAKE AIR TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-222, "Component Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Replace mass air flow sensor (with intake air temperature sensor) (bank 1).

# [EC-245] DTC P0127 IAT SENSOR › Diagnostic Procedure › 3. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . Refer to EC-219, "Wiring Diagram" .
        **>> INSPECTION END**

# [EC-245] DTC P0127 IAT SENSOR › Component Inspection › INTAKE AIR TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Check resistance between mass air flow sensor (with intake air temperature sensor) (bank 1) (1) terminals 5 and 6 under the following conditions.
[Figure PBIA9559J.]

| Intake air temperature °C (°F) | Resistance kΩ |
|---|---|
| 25 (77) | 1.800 - 2.200 |

2. If NG, replace mass air flow sensor (with intake air temperature sensor) (bank 1).
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-245] DTC P0127 IAT SENSOR › Removal and Installation › MASS AIR FLOW SENSOR — 2007 350Z service manual, Engine Control System

Refer to EM-15, "AIR CLEANER AND AIR DUCT" .
