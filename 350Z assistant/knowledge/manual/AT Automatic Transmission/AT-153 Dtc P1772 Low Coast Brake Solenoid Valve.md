# [AT-153 to AT-154] DTC P1772 LOW COAST BRAKE SOLENOID VALVE — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-153 to AT-154 (AT.pdf pages 153–154), parts group 31940, Revision: 2006 November.

In this file: Description (AT-153); CONSULT-III Reference Value (AT-153); On Board Diagnosis Logic (AT-153); Possible Cause (AT-153); DTC Confirmation Procedure (AT-153); Diagnostic Procedure (AT-154).

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Description — 2007 350Z service manual, Automatic Transmission

Low coast brake solenoid valve is turned ON or OFF by the TCM in response to signals sent from the PNP switch, vehicle speed sensor and accelerator pedal position sensor (throttle position sensor). Gears will then be shifted to the optimum position.

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1772 LC/B SOLENOID/CIRC” with CONSULT-III or 7th judgment flicker without CONSULT-III is detected when TCM detects an improper voltage drop when it tries to operate the solenoid valve.

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid circuit is open or shorted.)
• Low coast brake solenoid valve

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “MANU MODE SW” and “GEAR”.
3. Touch “START”.
4. Start engine.
5. Drive vehicle and maintain the following conditions for at least 5 consecutive seconds.
    **MANU MODE SW: ON GEAR: “1” or “2” (LC/B ON/OFF)**
6. If DTC is detected, go to AT-154, "Diagnostic Procedure" .

# [AT-153] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-154] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “ON OFF SOL” while driving.

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-154] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-154] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-154] DTC P1772 LOW COAST BRAKE SOLENOID VALVE › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-153, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
