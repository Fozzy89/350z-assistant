# [EC-625 to EC-626] DTC P1574 ASCD VEHICLE SPEED SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-625 to EC-626 (EC.pdf pages 625–626), parts group 31036, Revision: 2006 November.

In this file: Component Description (EC-625); On Board Diagnosis Logic (EC-625); DTC Confirmation Procedure (EC-625); Diagnostic Procedure (EC-626).

# [EC-625] DTC P1574 ASCD VEHICLE SPEED SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The ECM receives two vehicle speed sensor signals via CAN communication line. One is sent from “unified meter and A/C amp.”, and the other is from TCM (Transmission control module). The ECM uses these signals for ASCD control. Refer to EC-30, "AUTOMATIC SPEED CONTROL DEVICE (ASCD)"  for ASCD functions.

# [EC-625] DTC P1574 ASCD VEHICLE SPEED SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

• This self-diagnosis has the one trip detection logic.
• The MIL will not light up for this self-diagnosis.
**NOTE:**
• If DTC P1574 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC P1574 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
• If DTC P1574 is displayed with DTC P0500, first perform the trouble diagnosis for DTC P0500. Refer to EC-496, "DTC P0500 VSS"
• If DTC P1574 is displayed with DTC P0605, first perform the trouble diagnosis for DTC P0605. Refer to EC-512, "DTC P0605 ECM"

# [EC-625] DTC P1574 ASCD VEHICLE SPEED SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble Diagnosis Name | DTC Detecting Condition | Possible Cause |
|---|---|---|---|
| P1574 1574 | ASCD vehicle speed sensor | ECM detects a difference between two vehicle speed signals is out of the specified range. | • Harness or connectors (The CAN communication line is open or shorted.) • Unified meter and A/C amp. • VDC/TCS/ABS control unit (with VDC models) • ABS actuator and electric unit (control unit) (without VDC models) • Wheel sensor • TCM(A/T models) • ECM |

# [EC-625] DTC P1574 ASCD VEHICLE SPEED SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Step 3 may be conducted with the drive wheels lifted in the shop or by driving the vehicle. If a road test is expected to be easier, it is unnecessary to lift the vehicle.**

# [EC-625] DTC P1574 ASCD VEHICLE SPEED SENSOR › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Start engine (VDC switch or TCS switch OFF).
2. Select “DATA MONITOR” mode with CONSULT-III.
3. Drive the vehicle at more than 40 km/h (25 MPH).
4. Check DTC.
5. If DTC is detected, go to EC-626, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-626] DTC P1574 ASCD VEHICLE SPEED SENSOR › Diagnostic Procedure › 1. CHECK DTC WITH TCM — 2007 350Z service manual, Engine Control System

Check DTC with TCM. Refer to AT-37 . OK or NG
  OK    >> GO TO 2.
  NG    >> Perform trouble shooting relevant to DTC indicated.

# [EC-626] DTC P1574 ASCD VEHICLE SPEED SENSOR › Diagnostic Procedure › 2. CHECK DTC WITH “VDC/TSC/ABS CONTROL UNIT (WITH VDC MODELS)” OR “ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT) (WITHOUT VDC MODELS)” — 2007 350Z service manual, Engine Control System

Refer to BRC-82, "TROUBLE DIAGNOSIS"  or refer to BRC-42, "TROUBLE DIAGNOSIS" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace.

# [EC-626] DTC P1574 ASCD VEHICLE SPEED SENSOR › Diagnostic Procedure › 3. CHECK DTC WITH “UNIFIED METER AND A/C AMP.” — 2007 350Z service manual, Engine Control System

Refer to DI-4, "COMBINATION METERS" .
        **>> INSPECTION END**
