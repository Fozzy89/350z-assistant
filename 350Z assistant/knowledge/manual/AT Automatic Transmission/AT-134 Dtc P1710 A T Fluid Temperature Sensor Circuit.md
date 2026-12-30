# [AT-134 to AT-138] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-134 to AT-138 (AT.pdf pages 134–138), parts group 31940, Revision: 2006 November.

In this file: Description (AT-134); CONSULT-III Reference Value (AT-134); On Board Diagnosis Logic (AT-134); Possible Cause (AT-134); DTC Confirmation Procedure (AT-134); Wiring Diagram — AT — FTS (AT-135); Diagnostic Procedure (AT-136); Component Inspection (AT-138).

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Description — 2007 350Z service manual, Automatic Transmission

The A/T fluid temperature sensor detects the A/T fluid temperature and sends a signal to the TCM.

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition °C (°F) | Display value (Approx.) |
|---|---|---|
| ATF TEMP SE 1 | 0 (32) – 20 (68) – 80 (176) | 3.3 – 2.7 – 0.9 V |
| ATF TEMP SE 2 | 0 (32) – 20 (68) – 80 (176) | 3.3 – 2.5 – 0.7 V |

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1710 (A/T), P0710 (ENGINE) ATF TEMP SEN/CIRC” with CONSULT-III or 10th judgment flicker without CONSULT-III is detected when TCM receives an excessively low or high voltage from the sensor.

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Sensor circuit is open or shorted.)
• A/T fluid temperature sensors 1 and/or 2

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “VHCL/S SE-A/T”, “ACCELE POSI” and “SLCT LVR POSI”.
3. Start engine and maintain the following conditions for at least 10 minutes (Total). (It is not necessary to maintain continuously.)
    **VHCL/S SE-A/T: 10 km/h (6 MPH) or more ACCELE POSI: More than 1.0/8 SLCT LVR POSI: “D” position**
4. If DTC is detected, go to AT-136, "Diagnostic Procedure" .

# [AT-134] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-135] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Wiring Diagram — AT — FTS — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0374E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-FTS-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; PARK/NEUTRAL; POSITION SWITCH; (A/T FLUID; A/T FLUID; TEMPERATURE; SENSOR-2; SENSOR-1); F507; F505; OR; W/R; W/Y; A/T; ASSEMBLY; 19; 18; ATF; TCM; SENS1+; SENS1-; SENS2+; SENS2-; (TRANSMISSION; MODULE); CONTROL; F502; F503; 10; 11121314151617181920; 1234; 56; 78; GY; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-136] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 1. CHECK A/T FLUID TEMPERATURE SENSOR 1 SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Read out the value of “ATF TEMP SE 1”.

| Item name | Condition °C (°F) | Display value (Approx.) |
|---|---|---|
| ATF TEMP SE 1 | 0 (32) – 20 (68) – 80 (176) | 3.3 – 2.7 – 0.9 V |

OK or NG
  OK    >> GO TO 2.
  NG    >> GO TO 3.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-136] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 2. CHECK A/T FLUID TEMPERATURE SENSOR 2 SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Read out the value of “ATF TEMP SE 2”.

| Item name | Condition °C (°F) | Display value (Approx.) |
|---|---|---|
| ATF TEMP SE 2 | 0 (32) – 20 (68) – 80 (176) | 3.3 – 2.5 – 0.7 V |

OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 5.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-136] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 3. CHECK A/T FLUID TEMPERATURE SENSOR 1 — 2007 350Z service manual, Automatic Transmission

Check A/T fluid temperature sensor 1. Refer to AT-138, "A/T FLUID TEMPERATURE SENSOR 1" . OK or NG
  OK    >> GO TO 4.
  NG    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-136] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 4. CHECK SUB-HARNESS — 2007 350Z service manual, Automatic Transmission

1. Disconnect park/neutral position switch connector and TCM connector.
2. Check continuity between park/neutral position switch connector terminals and TCM connector terminals.
[Figure SCIA5461E. Text in the figure: DISCONNECT; T.S.; Park/neutral position switch; TCM connector; connector (Sub-harness side); (Sub-harness side); 1819.]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| Park/neutral position switch connector | F505 | 6 | Yes |
| TCM connector | F503 | 19 | Yes |
| Park/neutral position switch connector | F505 | 7 | Yes |
| TCM connector | F503 | 18 | Yes |

3. If OK, check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> Replace open circuit or short to ground and short to power in harness or connectors.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-137] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 5. CHECK A/T FLUID TEMPERATURE SENSOR 2 — 2007 350Z service manual, Automatic Transmission

Check A/T fluid temperature sensor 2. Refer to AT-138, "A/T FLUID TEMPERATURE SENSOR 2" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace A/T fluid temperature sensor 2. Refer to AT-223, "A/T FLUID TEMPERATURE SENSOR
          2 REMOVAL AND INSTALLATION" .

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-137] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 6. CHECK TERMINAL CORD ASSEMBLY — 2007 350Z service manual, Automatic Transmission

1. Disconnect A/T fluid temperature sensor 2 connector and TCM connector.
2. Check continuity between A/T fluid temperature sensor 2 connector terminals and TCM connector terminals.
[Figure SCIA5462E. Text in the figure: DISCONNECT; T.S.; A/T fluid temperature sensor; TCM connector; 2 connector (Terminal cord side); (Terminal cord side).]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| A/T fluid temperature sensor 2 connector | F507 | 1 | Yes |
| TCM connector | F502 | 3 | Yes |
| A/T fluid temperature sensor 2 connector | F507 | 2 | Yes |
| TCM connector | F502 | 5 | Yes |

3. If OK, check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> Replace open circuit or short to ground and short to power in harness or connectors.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-137] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 7. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

1. Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIRCUIT" .
2. Reinstall any part removed.
OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-137] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Diagnostic Procedure › 8. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-134, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 1.

Everyday words: check automatic trans fluid level, ATF dipstick, low trans fluid.

# [AT-138] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Component Inspection › A/T FLUID TEMPERATURE SENSOR 1 — 2007 350Z service manual, Automatic Transmission

1. Remove control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Check resistance between terminals.
[Figure SCIA5463E. Text in the figure: DISCONNECT; T.S.; Park/neutral position switch connector; (Park/neutral position switch side).]

| Name | Connector | Terminal | Temperature °C (°F) | Resistance (Approx.) |
|---|---|---|---|---|
| A/T fluid temperature sensor 1 | F505 | 6 – 7 | 0 (32) | 15 kΩ |
| A/T fluid temperature sensor 1 | F505 | 6 – 7 | 20 (68) | 6.5 kΩ |
| A/T fluid temperature sensor 1 | F505 | 6 – 7 | 80 (176) | 0.9 kΩ |

3. If NG, replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .

# [AT-138] DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT › Component Inspection › A/T FLUID TEMPERATURE SENSOR 2 — 2007 350Z service manual, Automatic Transmission

1. Remove A/T fluid temperature sensor 2. Refer to AT-223, "A/T FLUID TEMPERATURE SENSOR 2 REMOVAL AND INSTALLATION" .
2. Check resistance between terminals.
[Figure SCIA5271E. Text in the figure: -Thermometer; Wrapped; DISCONNECT; T.S..]

| Name | Connector | Terminal | Temperature °C (°F) | Resistance (Approx.) |
|---|---|---|---|---|
| A/T fluid temperature sensor 2 | F507 | 1 – 2 | 0 (32) | 10 kΩ |
| A/T fluid temperature sensor 2 | F507 | 1 – 2 | 20 (68) | 4 kΩ |
| A/T fluid temperature sensor 2 | F507 | 1 – 2 | 80 (176) | 0.5 kΩ |

3. If NG, replace A/T fluid temperature sensor 2. Refer to AT-223, "A/T FLUID TEMPERATURE SENSOR 2 REMOVAL AND INSTALLATION" .
