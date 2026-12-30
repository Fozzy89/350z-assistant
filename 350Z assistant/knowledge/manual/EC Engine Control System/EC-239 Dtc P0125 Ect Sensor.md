# [EC-239 to EC-242] DTC P0125 ECT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-239 to EC-242 (EC.pdf pages 239–242), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-239); On Board Diagnosis Logic (EC-239); DTC Confirmation Procedure (EC-240); Diagnostic Procedure (EC-241); Component Inspection (EC-242); Removal and Installation (EC-242).

# [EC-239] DTC P0125 ECT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The engine coolant temperature sensor is used to detect the engine coolant temperature. The sensor modifies a voltage signal from the ECM. The modified signal returns to the ECM as the engine coolant temperature input. The sensor uses a thermistor which is sensitive to the change in temperature. The electrical resistance of the thermistor decreases as temperature increases.
[Figure SEF594K. Text in the figure: Terminal ¬; Sensor; Gasket.]
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

Everyday words: coolant temp sensor resistance.

# [EC-239] DTC P0125 ECT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Engine coolant temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| −10 (14) | 4.4 | 7.0 - 11.4 |
| 20 (68) | 3.5 | 2.37 - 2.63 |
| 50 (122) | 2.2 | 0.68 - 1.00 |
| 90 (194) | 0.9 | 0.236 - 0.260 |

*: This data is reference values and is measured between ECM terminal 71 (Engine coolant temperature sensor) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-239] DTC P0125 ECT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P0125 is displayed with P0117 or P0118, first perform the trouble diagnosis for DTC P0117 or P0118. Refer to EC-223, "DTC P0117, P0118 ECT SENSOR" .**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0125 0125 | Insufficient engine coolant temperature for closed loop fuel control | • Voltage sent to ECM from the sensor is not practical, even when some time has passed after starting the engine. • Engine coolant temperature is insufficient for closed loop fuel control. | • Harness or connectors (High resistance in the circuit) • Engine coolant temperature sensor • Thermostat |

Everyday words: coolant temp sensor resistance.

# [EC-240] DTC P0125 ECT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Be careful not to overheat engine.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “DATA MONITOR” mode with CONSULT-III.
3. Check that “COOLAN TEMP/S” is above 10°C (50°F).
    **If it is above 10°C (50°F), the test result will be OK. If it is below 10°C (50°F), go to following step.**
4. Start engine and run it for 65 minutes at idle speed.
    **If “COOLAN TEMP/S” increases to more than 10°C (50°F) within 65 minutes, stop engine because the test result will be OK.**
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-241, "Diagnostic Procedure" .

Everyday words: coolant temp sensor resistance.

# [EC-240] DTC P0125 ECT SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

Everyday words: coolant temp sensor resistance.

# [EC-241] DTC P0125 ECT SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-241] DTC P0125 ECT SENSOR › Diagnostic Procedure › 2. CHECK ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-242, "Component Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Replace engine coolant temperature sensor.

Everyday words: coolant temp sensor resistance.

# [EC-242] DTC P0125 ECT SENSOR › Diagnostic Procedure › 3. CHECK THERMOSTAT OPERATION — 2007 350Z service manual, Engine Control System

When the engine is cold [lower than 70°C (158°F)] condition, grasp lower radiator hose and confirm the engine coolant does not flow. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace thermostat. Refer to CO-26, "WATER INLET AND THERMOSTAT ASSEMBLY"
          .

Everyday words: coolant temp sensor resistance.

# [EC-242] DTC P0125 ECT SENSOR › Diagnostic Procedure › 4. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . Refer to EC-225, "Wiring Diagram" .
        **>> INSPECTION END**

Everyday words: coolant temp sensor resistance.

# [EC-242] DTC P0125 ECT SENSOR › Component Inspection › ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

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

# [EC-242] DTC P0125 ECT SENSOR › Removal and Installation › ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to CO-28, "WATER OUTLET AND WATER PIPING" .

Everyday words: coolant temp sensor resistance.
