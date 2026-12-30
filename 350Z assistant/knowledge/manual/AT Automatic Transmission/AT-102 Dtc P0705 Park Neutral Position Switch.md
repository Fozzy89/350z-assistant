# [AT-102 to AT-105] DTC P0705 PARK/NEUTRAL POSITION SWITCH — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-102 to AT-105 (AT.pdf pages 102–105), parts group 32006, Revision: 2006 November.

In this file: Description (AT-102); CONSULT-III Reference Value (AT-102); On Board Diagnosis Logic (AT-102); Possible Cause (AT-102); DTC Confirmation Procedure (AT-102); Wiring Diagram — AT — PNP/SW (AT-103); Diagnostic Procedure (AT-104).

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Description — 2007 350Z service manual, Automatic Transmission

• PNP switch includes a transmission range switch.
• The transmission range switch detects the selector lever position and sends a signal to the TCM.

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| SLCT LVR POSI | Selector lever in “N” and “P” positions. | N/P |
| SLCT LVR POSI | Selector lever in “R” position. | R |
| SLCT LVR POSI | Selector lever in “D” position. | D |

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0705 PNP SW/CIRC” with CONSULT-III or 9th judgment flicker without CON- SULT-III is detected under the following conditions.
– When TCM does not receive the correct voltage signal from PNP switch 1, 2, 3 and 4 based on the gear position.
– When no other position but “P” position is detected from “N” position.

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors PNP switch 1, 2, 3, 4 and TCM circuit is open or shorted.
• PNP switch 1, 2, 3 and 4

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” or “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine.
5. Drive vehicle and maintain the following conditions for at least 2 consecutive seconds.
    **ACCELE POSI: More than 1.0/8**
6. If DTC is detected, go to AT-104, "Diagnostic Procedure" .

# [AT-102] DTC P0705 PARK/NEUTRAL POSITION SWITCH › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-103] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Wiring Diagram — AT — PNP/SW — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWM0248E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-PNP/SW-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; TO AT-; VSSA/T; 13; 12; A/T FLUID; (VIN); C1; (VOUT) (GND); C2; C3; PARK/; SENSOR-1; TEMPERATURE; NEUTRAL; POSITION; SWITCH; F505; F506; S1; S2; S3; S4; 10; BR; GY; OR; A/T; ASSEMBLY; TO AT-FTS; 14; 11; INH-SW1; INH-SW2; INH-SW3; INH-SW4; TCM; (TRANSMISSION; CONTROL MODULE); F503; 11121314151617181920; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-104] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 1. CHECK PNP SW CIRCUIT — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Check if correct selector lever position (N/P, R or D) is displayed as selector lever is moved into each position.

| Item name | Condition | Display value |
|---|---|---|
| SLCT LVR POSI | Selector lever in “N” and “P” positions. | N/P |
| SLCT LVR POSI | Selector lever in “R” position. | R |
| SLCT LVR POSI | Selector lever in “D” position. | D |

OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 2.

# [AT-104] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-104] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-105] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 4. CHECK SUB-HARNESS — 2007 350Z service manual, Automatic Transmission

1. Remove control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disconnect park/neutral position switch connector and TCM connector.
3. Check continuity between park/neutral position switch connector terminals and TCM connector terminals.
[Figure SCIA5457E. Text in the figure: DISCONNECT; COFF; T.S.; Park/neutral position switch; TCM connector; connector (Sub-harness side); (Sub-harness side); 123; 11121314; 1,2,3,5; 11,12,13,14,.]

(NOT THE END: step 4 and the rest are on [AT-105]. Search for them before giving this procedure.)

# [AT-105] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 4. CHECK SUB-HARNESS (continued) — 2007 350Z service manual, Automatic Transmission

(Steps 1 to 3 come before this, on [AT-105].)

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| Park/neutral position switch connector | F505 | 1 | Yes |
| TCM connector | F503 | 13 | Yes |
| Park/neutral position switch connector | F505 | 2 | Yes |
| TCM connector | F503 | 11 | Yes |
| Park/neutral position switch connector | F505 | 3 | Yes |
| TCM connector | F503 | 12 | Yes |
| Park/neutral position switch connector | F505 | 5 | Yes |
| TCM connector | F503 | 14 | Yes |

4. If OK, check harness for short to ground and short to power.
5. Reinstall any part removed.
OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Replace open circuit or short to ground and short to power in harness or connectors.

# [AT-105] DTC P0705 PARK/NEUTRAL POSITION SWITCH › Diagnostic Procedure › 5. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-102, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
