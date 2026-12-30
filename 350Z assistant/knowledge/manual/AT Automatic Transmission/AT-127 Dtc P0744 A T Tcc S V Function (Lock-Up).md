# [AT-127 to AT-128] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-127 to AT-128 (AT.pdf pages 127–128), parts group 31940, Revision: 2006 November.

In this file: Description (AT-127); CONSULT-III Reference Value (AT-127); On Board Diagnosis Logic (AT-127); Possible Cause (AT-127); DTC Confirmation Procedure (AT-127); Diagnostic Procedure (AT-128).

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Description — 2007 350Z service manual, Automatic Transmission

This malfunction is detected when the A/T does not shift into 5th gear position or the torque converter clutch does not lock-up as instructed by the TCM. This is not only caused by electrical malfunction (circuits open or shorted) but also by mechanical malfunction such as control valve sticking, improper solenoid valve operation, etc.

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| TCC SOLENOID | Lock-up is active | 0.4 – 0.6 A |

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0744 A/T TCC S/V FNCTN” with CONSULT-III or 3rd judgment flicker without CONSULT-III is detected under the following conditions.
– When A/T cannot perform lock-up even if electrical circuit is good.
– When TCM detects as irregular by comparing difference value with slip rotation.

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid circuit is open or shorted.)
• Torque converter clutch solenoid valve
• Hydraulic control circuit

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Start engine.
2. Select “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Drive vehicle and maintain the following conditions for at least 30 consecutive seconds.
    **ACCELE POSI: More than 1.0/8 SLCT LVR POSI: “D” position TCC SOLENOID: 0.4 – 0.6 A VEHICLE SPEED: 80 km/h (50 MPH) or more Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
4. If DTC is detected, go to AT-128, "Diagnostic Procedure" .

# [AT-127] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-128] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “TCC SOLENOID” while driving.

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| TCC SOLENOID | Lock-up is active | 0.4 – 0.6 A |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-128] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-128] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-128] DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP) › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-127, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
