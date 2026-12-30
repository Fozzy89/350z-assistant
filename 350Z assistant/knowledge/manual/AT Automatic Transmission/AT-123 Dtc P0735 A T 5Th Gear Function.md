# [AT-123 to AT-124] DTC P0735 A/T 5TH GEAR FUNCTION — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-123 to AT-124 (AT.pdf pages 123–124), parts group 31940, Revision: 2006 November.

In this file: Description (AT-123); On Board Diagnosis Logic (AT-123); Possible Cause (AT-123); DTC Confirmation Procedure (AT-123); Diagnostic Procedure (AT-124).

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › Description — 2007 350Z service manual, Automatic Transmission

This malfunction is detected when the A/T does not shift into 5th gear position as instructed by TCM. This is not only caused by electrical malfunction (circuits open or shorted) but also by mechanical malfunction such as control valve sticking, improper solenoid valve operation.

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0735 A/T 5TH GR FNCTN” with CONSULT-III or 22th judgment flicker without CONSULT-III is detected when TCM detects any inconsistency in the actual gear ratio.

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid circuits are open or shorted.)
• Input clutch solenoid valve
• Front brake solenoid valve
• Direct clutch solenoid valve
• High and low reverse clutch solenoid valve
• Each clutch
• Hydraulic control circuit

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Start the engine and select “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
2. Make sure that “ATF TEMP 1” is within the following range.
    **ATF TEMP 1: 20°C – 140°C**
    If out of range, drive vehicle to warm ATF or stop engine to cool ATF.
3. Select “5TH GR FNCTN P0735” of “DTC WORK SUPPORT” mode for “TRANSMISSION” with CON- SULT-III.
4. Drive vehicle and maintain the following conditions.

(NOT THE END: step 5 and the rest are on [AT-123]. Search for them before giving this procedure.)

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Automatic Transmission

(Steps 1 to 4 come before this, on [AT-123].)

**VEHICLE SPEED: 10 km/h (6 MPH) or more ACCELE POSI: 0.6/8 or more ENGINE SPEED: TURBINE REV − 50 rpm or more TURBINE REV: 300 rpm or more GEAR: “5” position MANU MODE SW: ON**
5. Keep the current driving status for at least 5 consecutive seconds if CONSULT-III screen changes from “OUT OF CONDITION” to “TESTING”.
    **CAUTION:**
    **If “TESTING” does not appear on CONSULT-III for a long time, select “SELF-DIAG RESULTS”. In case a 1st trip DTC other than P0735 is shown, refer to “AT-86, "Display Items List" ”.**
    If “COMPLETED RESULT NG” is detected, go to AT-124, "Diagnostic Procedure" . If “STOP VEHICLE” is detected, go to the following step.
6. Stop vehicle.
7. Drive vehicle in “D” position allowing it to shift from 1st to 5th gear and check shift timing and shift shock.
– Touch “OK” to complete the inspection when normally shifted from the 1st to 5th gear.

# [AT-123] DTC P0735 A/T 5TH GEAR FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Automatic Transmission

– Touch “NG” when an unusual shift shock, etc. occurs in spite of shifting from the 1st to 5th gear. Go to AT-52, "ROAD TEST" .

# [AT-124] DTC P0735 A/T 5TH GEAR FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Automatic Transmission

– Perform AT-86, "SELF-DIAGNOSTIC RESULT MODE"  when not shifted from the 1st to 5th gear. (Neither “OK” nor “NG” are indicated.)

# [AT-124] DTC P0735 A/T 5TH GEAR FUNCTION › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-124] DTC P0735 A/T 5TH GEAR FUNCTION › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-124] DTC P0735 A/T 5TH GEAR FUNCTION › Diagnostic Procedure › 3. DETECT MALFUNCTION ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-124] DTC P0735 A/T 5TH GEAR FUNCTION › Diagnostic Procedure › 4. REPLACE CONTROL VALVE WITH TCM — 2007 350Z service manual, Automatic Transmission

1. Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Perform AT-123, "DTC Confirmation Procedure" .
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Confirm malfunction phenomena by “ROAD TEST” to repair malfunctioning part. Refer to AT-52,
          "ROAD TEST" .
