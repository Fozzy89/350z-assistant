# [AT-139 to AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-139 to AT-140 (AT.pdf pages 139–140), parts group 24814, Revision: 2006 November.

In this file: Description (AT-139); CONSULT-III Reference Value (AT-139); On Board Diagnosis Logic (AT-139); Possible Cause (AT-139); DTC Confirmation Procedure (AT-139); Diagnostic Procedure (AT-140).

# [AT-139] DTC P1721 VEHICLE SPEED SENSOR MTR › Description — 2007 350Z service manual, Automatic Transmission

The vehicle speed sensor·MTR signal is transmitted from combination meter to TCM by CAN communication line. The signal functions as an auxiliary device to revolution sensor when it is malfunctioning. The TCM will then use the vehicle speed sensor·MTR signal.

# [AT-139] DTC P1721 VEHICLE SPEED SENSOR MTR › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| VHCL/S SE-MTR | During driving | Approximately matches the speedometer reading. |

# [AT-139] DTC P1721 VEHICLE SPEED SENSOR MTR › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is not an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1721 VEH SPD SE/CIR-MTR” with CONSULT-III is detected when TCM does not receive the proper vehicle speed sensor MTR signal (input by CAN communication) from unified meter and A/C amp.

# [AT-139] DTC P1721 VEHICLE SPEED SENSOR MTR › Possible Cause — 2007 350Z service manual, Automatic Transmission

Harness or connectors (Sensor circuit is open or shorted.)

# [AT-139] DTC P1721 VEHICLE SPEED SENSOR MTR › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine and maintain the following conditions for at least 5 consecutive seconds.
    **VHCL/S SE-MTR: 30 km/h (19 MPH) or more ACCELE POSI: 1.0/8 or less**
5. If DTC is detected, go to AT-140, "Diagnostic Procedure" .

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is malfunction in the CAN communication indicated in the result?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 2. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Drive vehicle and read out the value of “VHCL/S SE-MTR”.

| Item name | Condition | Display value |
|---|---|---|
| VHCL/S SE-MTR | During driving | Approximately matches the speedometer reading. |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 3. CHECK UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Automatic Transmission

Check unified meter and A/C amp. Refer to DI-44, "UNIFIED METER AND A/C AMP" . OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-139, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 5.

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 5. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace damaged parts.

# [AT-140] DTC P1721 VEHICLE SPEED SENSOR MTR › Diagnostic Procedure › 6. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.
