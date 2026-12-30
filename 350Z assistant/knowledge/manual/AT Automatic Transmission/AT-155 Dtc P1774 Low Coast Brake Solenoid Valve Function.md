# [AT-155 to AT-156] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-155 to AT-156 (AT.pdf pages 155–156), parts group 31940, Revision: 2006 November.

In this file: Description (AT-155); CONSULT-III Reference Value (AT-155); On Board Diagnosis Logic (AT-155); Possible Cause (AT-155); DTC Confirmation Procedure (AT-155); Diagnostic Procedure (AT-156).

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Description — 2007 350Z service manual, Automatic Transmission

• Low coast brake solenoid valve is turned ON or OFF by the TCM in response to signals sent from the PNP switch, vehicle speed sensor and accelerator pedal position sensor (throttle position sensor). Gears will then be shifted to the optimum position.
• This is not only caused by electrical malfunction (circuits open or shorted) but also by mechanical malfunction such as control valve sticking, improper solenoid valve operation.

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |
| ATF PRES SW 2 | Low coast brake engaged. Refer to AT-19 . | ON |
| ATF PRES SW 2 | Low coast brake disengaged. Refer to AT-19 . | OFF |

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1774 LC/B SOLENOID FNCT” with CONSULT-III or 7th judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM detects that actual gear ratio is irregular, and relation between gear position and condition of ATF pressure switch 2 is irregular during depressing accelerator pedal (Other than during shift change)
– When TCM detects that relation between gear position and condition of ATF pressure switch 2 is irregular during releasing accelerator pedal (Other than during shift change)

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (The solenoid and switch circuits are open or shorted.)
• Low coast brake solenoid valve
• ATF pressure switch 2

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Start engine.
2. Accelerate vehicle to maintain the following conditions.
    **MANU MODE SW: ON GEAR: “1” or “2” (LC/B ON/OFF)**
3. Perform step 2 again.
4. Turn ignition switch OFF, then perform step 1 to 3 again.
5. Check “SELF-DIAG RESULTS” mode for “TRANSMISSION” with CONSULT-III. If DTC (P1774) is detected, refer to AT-156, "Diagnostic Procedure" . If DTC (P1772) is detected, go to AT-154, "Diagnostic Procedure" .

# [AT-155] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-156] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Diagnostic Procedure › 1. CHECK INPUT SIGNALS — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Drive vehicle in the manual mode (“1” or “2” gear), and confirm the ON/OFF actuation of the “ATF PRES SW 2” and “ON OFF SOL”.

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |
| ATF PRES SW 2 | Low coast brake engaged. Refer to AT-19 . | ON |
| ATF PRES SW 2 | Low coast brake disengaged. Refer to AT-19 . | OFF |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-156] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-156] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-156] DTC P1774 LOW COAST BRAKE SOLENOID VALVE FUNCTION › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-155, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
