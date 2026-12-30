# [AT-131 to AT-133] DTC P1705 THROTTLE POSITION SENSOR — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-131 to AT-133 (AT.pdf pages 131–133), parts group 22620, Revision: 2006 November.

In this file: Description (AT-131); CONSULT-III Reference Value (AT-131); On Board Diagnosis Logic (AT-131); Possible Cause (AT-131); DTC Confirmation Procedure (AT-131); Diagnostic Procedure (AT-132).

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › Description — 2007 350Z service manual, Automatic Transmission

Electric throttle control actuator consists of throttle control motor, accelerator pedal position sensor, throttle position sensor, etc. The actuator sends a signal to the ECM, and ECM sends signals to TCM with CAN communication.

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| ACCELE POSI | Released accelerator pedal. | 0.0/8 |
| ACCELE POSI | Fully depressed accelerator pedal. | 8.0/8 |

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1705 TP SEN/CIRC A/T” with CONSULT-III or 15th judgment flicker without CONSULT-III is detected when TCM does not receive the proper accelerator pedal position signals (input by CAN communication) from ECM.

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › Possible Cause — 2007 350Z service manual, Automatic Transmission

Harness or connectors (Sensor circuit is open or shorted.)

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine and let it idle for 1 second.
5. If DTC is detected, go to AT-132, "Diagnostic Procedure" .

# [AT-131] DTC P1705 THROTTLE POSITION SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-132] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-132] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 2. CHECK DTC WITH TCM — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Depress accelerator pedal and read out the value of “ACCELE POSI”.

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| ACCELE POSI | Released accelerator pedal. | 0.0/8 |
| ACCELE POSI | Fully depressed accelerator pedal. | 8.0/8 |

4. Select “SELF-DIAG RESULTS” mode for “A/T” with CONSULT-III. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE"
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [AT-132] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 3. CHECK DTC WITH ECM — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELF-DIAG RESULTS” mode for “ENGINE” with CONSULT-III. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
OK or NG
  OK    >> GO TO 4.
  NG    >> Check the DTC detected item. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
          • If CAN communication line is detected, go to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .

# [AT-132] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-131, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 5.

# [AT-132] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 5. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace damaged parts.

# [AT-133] DTC P1705 THROTTLE POSITION SENSOR › Diagnostic Procedure › 6. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.
