# [AT-94 to AT-96] DTC U1000 CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-94 to AT-96 (AT.pdf pages 94–96), parts group 23710, Revision: 2006 November.

In this file: Description (AT-94); On Board Diagnosis Logic (AT-94); Possible Cause (AT-94); DTC Confirmation Procedure (AT-94); Wiring Diagram — AT — CAN (AT-95); Diagnostic Procedure (AT-96).

# [AT-94] DTC U1000 CAN COMMUNICATION LINE › Description — 2007 350Z service manual, Automatic Transmission

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent malfunction detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN-H line, CAN-L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [AT-94] DTC U1000 CAN COMMUNICATION LINE › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “U1000 CAN COMM CIRCUIT” with CONSULT-III or 17th judgment flicker without CONSULT-III is detected when TCM cannot communicate to other control units.

# [AT-94] DTC U1000 CAN COMMUNICATION LINE › Possible Cause — 2007 350Z service manual, Automatic Transmission

Harness or connectors (CAN communication line is open or shorted.)

# [AT-94] DTC U1000 CAN COMMUNICATION LINE › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” or “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine and wait for at least 6 seconds.
4. If DTC is detected, go to AT-96, "Diagnostic Procedure" .

# [AT-94] DTC U1000 CAN COMMUNICATION LINE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-95] DTC U1000 CAN COMMUNICATION LINE › Wiring Diagram — AT — CAN — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWM0259E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-CAN-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; :DATA LINE; TO LAN-CAN; BR; L/Y; A/T; CAN-H; CAN-L; TCM; (TRANSMISSION; ASSEMBLY; CONTROL; F6; MODULE); F502; 10; GY; 123; 456; 78; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-96] DTC U1000 CAN COMMUNICATION LINE › Wiring Diagram — AT — CAN (continued) — 2007 350Z service manual, Automatic Transmission

TCM terminals and data are reference value. Measured between each terminal and ground.

| Terminal | Wire color | Item | Condition | Data (Approx.) |
|---|---|---|---|---|
| 3 | L | CAN-H | — | — |
| 8 | P | CAN-L | — | — |

# [AT-96] DTC U1000 CAN COMMUNICATION LINE › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION CIRCUIT — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON and start engine.
2. Select “SELF-DIAG RESULTS” mode for “TRANSMISSION” with CONSULT-III.
Is any malfunction of the “CAN COMM CIRCUIT” indicated?
  YES    >> Print out CONSULT-III screen, GO TO LAN section. Refer to LAN-48, "CAN System Specification
          Chart" .
  **NO    >> INSPECTION END**
