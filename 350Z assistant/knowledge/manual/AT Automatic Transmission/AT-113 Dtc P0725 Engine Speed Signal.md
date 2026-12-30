# [AT-113 to AT-114] DTC P0725 ENGINE SPEED SIGNAL — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-113 to AT-114 (AT.pdf pages 113–114), parts group 24825, Revision: 2006 November.

In this file: Description (AT-113); CONSULT-III Reference Value (AT-113); On Board Diagnosis Logic (AT-113); Possible Cause (AT-113); DTC Confirmation Procedure (AT-113); Diagnostic Procedure (AT-114).

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › Description — 2007 350Z service manual, Automatic Transmission

The engine speed signal is sent from the ECM to the TCM.

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| ENGINE SPEED | Engine running | Closely matches the tachometer reading. |

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0725 ENGINE SPEED SIG” with CONSULT-III or 16th judgment flicker without CONSULT-III is detected when TCM does not receive the ignition signal from ECM during engine cranking or running.

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › Possible Cause — 2007 350Z service manual, Automatic Transmission

Harness or connectors (ECM to TCM circuit is open or shorted.)

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “VHCL/S SE-A/T”, “ACCELE POSI” and “SLCT LVR POSI”.
3. Touch “START”.
4. Start engine and maintain the following conditions for at least 10 consecutive seconds.
    **VHCL/S SE-A/T: 10 km/h (6 MPH) or more ACCELE POSI: More than 1.0/8 SLCT LVR POSI: “D” position**
5. If DTC is detected, go to AT-114, "Diagnostic Procedure" .

# [AT-113] DTC P0725 ENGINE SPEED SIGNAL › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-114] DTC P0725 ENGINE SPEED SIGNAL › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-114] DTC P0725 ENGINE SPEED SIGNAL › Diagnostic Procedure › 2. CHECK DTC WITH TCM — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. While monitoring engine speed, check for engine speed change corresponding to wide-open throttle position signal.

| Item name | Condition | Display value |
|---|---|---|
| ENGINE SPEED | Engine running | Closely matches the tachometer reading. |

OK or NG
  OK    >> GO TO 3.
  NG    >> Check the ignition signal circuit. Refer to EC-698, "IGNITION SIGNAL" .

# [AT-114] DTC P0725 ENGINE SPEED SIGNAL › Diagnostic Procedure › 3. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-113, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 4.

# [AT-114] DTC P0725 ENGINE SPEED SIGNAL › Diagnostic Procedure › 4. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 5.
  NG    >> Repair or replace damaged parts.

# [AT-114] DTC P0725 ENGINE SPEED SIGNAL › Diagnostic Procedure › 5. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.
