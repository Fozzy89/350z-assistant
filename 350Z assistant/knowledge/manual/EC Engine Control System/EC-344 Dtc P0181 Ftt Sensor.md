# [EC-344 to EC-347] DTC P0181 FTT SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-344 to EC-347 (EC.pdf pages 344–347), parts group 22630, Revision: 2006 November.

In this file: Component Description (EC-344); On Board Diagnosis Logic (EC-344); DTC Confirmation Procedure (EC-344); Wiring Diagram (EC-345); Diagnostic Procedure (EC-346); Component Inspection (EC-347); Removal and Installation (EC-347).

# [EC-344] DTC P0181 FTT SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The fuel tank temperature sensor is used to detect the fuel temperature inside the fuel tank. The sensor modifies a voltage signal from the ECM. The modified signal returns to the ECM as the fuel temperature input. The sensor uses a thermistor which is sensitive to the change in temperature. The electrical resistance of the thermistor decreases as temperature increases.
[Figure PBIB1665E. Text in the figure: View with glove box tray and; inspection hole cover removed; Fuel level sensor unit and; Front; fuel pump harness connector; 11V.]
**<Reference data>**
[Figure SEF012P. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 20t; kΩ; -Acceptable; Resistance; 1.0; 0.8; 0.4; 0.2; 0.1; (32) (68)(104)(140)(176)(212); 100; Temperature °C (°F).]

# [EC-344] DTC P0181 FTT SENSOR › Component Description (continued) — 2007 350Z service manual, Engine Control System

| Fluid temperature °C (°F) | Voltage* V | Resistance kΩ |
|---|---|---|
| 20 (68) | 3.5 | 2.3 - 2.7 |
| 50 (122) | 2.2 | 0.79 - 0.90 |

*: This data is reference values and is measured between ECM terminal 106 (Fuel tank temperature sensor) and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

# [EC-344] DTC P0181 FTT SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0181 0181 | Fuel tank temperature sensor circuit range/ performance | Rationally incorrect voltage from the sensor is sent to ECM, compared with the voltage signals from engine coolant temperature sensor and intake air temperature sensor. | • Harness or connectors (The sensor circuit is open or shorted) • Fuel tank temperature sensor |

# [EC-344] DTC P0181 FTT SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 10 seconds.
2. Check 1st trip DTC. If 1st trip DTC is detected, go to EC-346, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to following step.
3. Select “DATA MONITOR” mode with CONSULT-III.
4. Check “COOLAN TEMP/S” value. If “COOLAN TEMP/S” is less than 60°C (140°F), the result will be OK. If “COOLAN TEMP/S” is above 60°C (140°F), go to the following step.
5. Cool engine down until “COOLAN TEMP/S” is less than 60°C (140°F).
6. Wait at least 10 seconds.
7. Check 1st trip DTC.
8. If 1st trip DTC is detected, go to EC-346, "Diagnostic Procedure" .

# [EC-344] DTC P0181 FTT SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-345] DTC P0181 FTT SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1640E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-FTTS-01; IGNITION SWITCH; : DETECTABLE LINE FOR DTC; BATTERY; ON OR START; : NON-DETECTABLE LINE FOR DTC; FUSE BLOCK; REFER TO PG-POWER.; 10A; (J/B); 19; 12; M4; 8A; 2A; R/W; Y/G; ECM; TF; M71; 106; M12; 50J; L/W; B1; FUEL LEVEL; SENSOR UNIT; AND FUEL PUMP; (FUEL TANK; TEMPERATURE; SENSOR); B27; OR; 46J; R/B; 22; 36; BATT; IGN; SENS; FUEL; UNIFIED METER; GND; AND A/C AMP.; M49;

# [EC-345] DTC P0181 FTT SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1640E, text continued: (POWER); 29; 30; M66; M30; REFER TO THE FOLLOWING.; 97101; 105; 109; 113; 117; 121; 125; -SUPER MULTIPLE; 21; 23; 24; 25; 26; 27; 28; 98; 102; 110; 114; 118; 122; 126; JUNCTION (SMJ); 31; 32; 33; 34; 35; H.S.; 99; 103; 107; 111; 115; 119; 123; 127; -FUSE BLOCK-JUNCTION; GY;
[Wiring diagram TBWT1640E, text continued: 100104108112116120; 124; 128; BOX (J/B).]

# [EC-346] DTC P0181 FTT SENSOR › Diagnostic Procedure › 1. CHECK DTC WITH “UNIFIED METER AND A/C AMP.” — 2007 350Z service manual, Engine Control System

Refer to DI-47, "SELF-DIAGNOSTIC RESULTS" . OK or NG
  OK    >> GO TO 2.
  NG    >> Go to DI-19, "Fuel Level Sensor Signal Inspection" .

# [EC-346] DTC P0181 FTT SENSOR › Diagnostic Procedure › 2. CHECK FUEL TANK TEMPERATURE SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect “fuel level sensor unit and fuel pump” harness connector.
[Figure PBIB1665E. Text in the figure: View with glove box tray and; inspection hole cover removed; Fuel level sensor unit and; Front; fuel pump harness connector; 11V.]
2. Turn ignition switch ON.
3. Check voltage between “fuel level sensor unit and fuel pump” terminal 4 and ground with CONSULT-III or tester.
[Figure PBIB0932E. Text in the figure: DISCONNECT; T.S.; 543.]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-346] DTC P0181 FTT SENSOR › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors B1, M12
• Harness for open or short between ECM and “fuel level sensor unit and fuel pump”
        >> Repair open circuit or short to ground or short to power in harness or connector.

# [EC-346] DTC P0181 FTT SENSOR › Diagnostic Procedure › 4. CHECK FUEL TANK TEMPERATURE SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect “unified meter and A/C amp.” harness connector M49.
3. Check harness continuity between “fuel level sensor unit and fuel pump” terminal 5 and “unified meter and A/C amp.” terminal 36. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-347] DTC P0181 FTT SENSOR › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors B1, M12
• Harness for open or short between “fuel level sensor unit and fuel pump” and “unified meter and A/C amp.”
        >> Repair open circuit or short to ground or short to power in harness or connector.

# [EC-347] DTC P0181 FTT SENSOR › Diagnostic Procedure › 6. CHECK FUEL TANK TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-347, "Component Inspection" . OK or NG
  OK    >> GO TO 7.
  NG    >> Replace fuel level sensor unit.

# [EC-347] DTC P0181 FTT SENSOR › Diagnostic Procedure › 7. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-347] DTC P0181 FTT SENSOR › Component Inspection › FUEL TANK TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

1. Remove fuel level sensor unit.
2. Check resistance between “fuel level sensor unit and fuel pump” terminals 4 and 5 by heating with hot water as shown in the figure.
[Figure PBIB0931E. Text in the figure: Hot water; DISCONNECT.]

| Temperature °C (°F) | Resistance kΩ |
|---|---|
| 20 (68) | 2.3 - 2.7 |
| 50 (122) | 0.79 - 0.90 |

3. If NG, replace fuel level sensor unit.

# [EC-347] DTC P0181 FTT SENSOR › Removal and Installation › FUEL TANK TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to FL-4, "FUEL LEVEL SENSOR UNIT, FUEL FILTER AND FUEL PUMP ASSEMBLY" .
