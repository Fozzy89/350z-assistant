# [AT-129 to AT-130] DTC P0745 LINE PRESSURE SOLENOID VALVE — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-129 to AT-130 (AT.pdf pages 129–130), parts group 31940, Revision: 2006 November.

In this file: Description (AT-129); CONSULT-III Reference Value (AT-129); On Board Diagnosis Logic (AT-129); Possible Cause (AT-129); DTC Confirmation Procedure (AT-129); Diagnostic Procedure (AT-130).

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › Description — 2007 350Z service manual, Automatic Transmission

The line pressure solenoid valve regulates oil pump discharge pressure to suit the driving condition in response to a signal sent from the TCM.

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| LINE PRES SOL | During driving | 0.2 – 0.6 A |

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0745 L/PRESS SOL/CIRC” with CONSULT-III or 4th judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM detects an improper voltage drop when it tries to operate the solenoid valve.
– When TCM detects as irregular by comparing target value with monitor value.

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid circuit is open or shorted.)
• Line pressure solenoid valve

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine and wait at least 5 seconds.
5. If DTC is detected, go to “AT-130, "Diagnostic Procedure" .

# [AT-129] DTC P0745 LINE PRESSURE SOLENOID VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-130] DTC P0745 LINE PRESSURE SOLENOID VALVE › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “LINE PRES SOL” while driving.

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| LINE PRES SOL | During driving | 0.2 – 0.6 A |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-130] DTC P0745 LINE PRESSURE SOLENOID VALVE › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-130] DTC P0745 LINE PRESSURE SOLENOID VALVE › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-130] DTC P0745 LINE PRESSURE SOLENOID VALVE › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-129, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
