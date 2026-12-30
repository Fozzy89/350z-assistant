# [AT-141 to AT-142] DTC P1730 A/T INTERLOCK — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-141 to AT-142 (AT.pdf pages 141–142), parts group 00000, Revision: 2006 November.

In this file: Description (AT-141); On Board Diagnosis Logic (AT-141); Possible Cause (AT-141); DTC Confirmation Procedure (AT-141); Judgment of A/T Interlock (AT-141); Diagnostic Procedure (AT-142).

# [AT-141] DTC P1730 A/T INTERLOCK › Description — 2007 350Z service manual, Automatic Transmission

Fail-safe function to detect interlock conditions.

# [AT-141] DTC P1730 A/T INTERLOCK › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1730 A/T INTERLOCK” with CONSULT-III or 12th judgment flicker without CONSULT-III is detected when TCM does not receive the proper voltage signal from the sensor and switch.
• TCM monitors and compares gear position and conditions of each ATF pressure switch when gear is steady.

# [AT-141] DTC P1730 A/T INTERLOCK › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid and switch circuit is open or shorted.)
• Low coast brake solenoid valve
• ATF pressure switch 2

# [AT-141] DTC P1730 A/T INTERLOCK › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine.
5. Drive vehicle and maintain the following conditions for at least 2 consecutive seconds.
    **SLCT LVR POSI: “D” position**
6. If DTC is detected, go to AT-142, "Diagnostic Procedure" .

# [AT-141] DTC P1730 A/T INTERLOCK › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-141] DTC P1730 A/T INTERLOCK › Judgment of A/T Interlock — 2007 350Z service manual, Automatic Transmission

• When A/T Interlock is judged to be malfunctioning, the vehicle should be fixed in 2nd gear, and should be set in a condition in which it can travel.
    **NOTE:**
    **When the vehicle is driven fixed in 2nd gear, a turbine revolution sensor malfunction is displayed, but this is not a turbine revolution sensor malfunction.**
• When interlock is detected at the 3rd gear or more, it is locked at the 2nd gear.

# [AT-142] DTC P1730 A/T INTERLOCK › Diagnostic Procedure › 1. SELF-DIAGNOSIS — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Drive vehicle.
2. Stop vehicle and turn ignition switch OFF.
3. Turn ignition switch ON.
4. Select “SELF-DIAG RESULTS” mode for “TRANSMISSION” with CONSULT-III.
  **Without CONSULT-III**
1. Drive vehicle.
2. Stop vehicle and turn ignition switch OFF.
3. Turn ignition switch ON.
4. Perform self-diagnosis. Refer to AT-92, "TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS)" .
OK or NG
  OK    >> GO TO 2.
  NG    >> Check low coast brake solenoid valve circuit and function. Refer to AT-153, "DTC P1772 LOW
          COAST BRAKE SOLENOID VALVE" , AT-155, "DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION" .

# [AT-142] DTC P1730 A/T INTERLOCK › Diagnostic Procedure › 2. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-141, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 3.

# [AT-142] DTC P1730 A/T INTERLOCK › Diagnostic Procedure › 3. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-142] DTC P1730 A/T INTERLOCK › Diagnostic Procedure › 4. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.
