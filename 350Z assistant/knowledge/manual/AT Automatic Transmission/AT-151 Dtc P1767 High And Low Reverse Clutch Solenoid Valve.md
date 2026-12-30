# [AT-151 to AT-152] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-151 to AT-152 (AT.pdf pages 151–152), parts group 31940, Revision: 2006 November.

In this file: Description (AT-151); CONSULT-III Reference Value (AT-151); On Board Diagnosis Logic (AT-151); Possible Cause (AT-151); DTC Confirmation Procedure (AT-151); Diagnostic Procedure (AT-152).

# [AT-151] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Description — 2007 350Z service manual, Automatic Transmission

High and low reverse clutch solenoid valve is controlled by the TCM in response to signals sent from the PNP switch, vehicle speed sensor and accelerator pedal position sensor (throttle position sensor). Gears will then be shifted to the optimum position.

# [AT-151] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| HLR/C SOL | High and low reverse clutch disengaged. Refer to AT-19 . | 0.6 – 0.8 A |
| HLR/C SOL | High and low reverse clutch engaged. Refer to AT-19 . | 0 – 0.05 A |

# [AT-151] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1767 HLR/C SOL/CIRC” with CONSULT-III or 8th judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM detects an improper voltage drop when it tries to operate the solenoid valve.
– When TCM detects as irregular by comparing target value with monitor value.

# [AT-151] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Solenoid circuit is open or shorted.)
• High and low reverse clutch solenoid valve

# [AT-151] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “ACCELE POSI”, “SLCT LVR POSI” and “GEAR”.
3. Touch “START”.
4. Start engine.
5. Drive vehicle and maintain the following conditions for at least 5 consecutive seconds.
    **ACCELE POSI: 1.5/8 – 2.0/8 SLCT LVR POSI: “D” position GEAR: “2” → “3” (HLR/C ON/OFF) Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
6. If DTC is detected, go to AT-152, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III”.

# [AT-152] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “HLR/C SOL” while driving.

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| HLR/C SOL | High and low reverse clutch disengaged. Refer to AT-19 . | 0.6 – 0.8 A |
| HLR/C SOL | High and low reverse clutch engaged. Refer to AT-19 . | 0 – 0.05 A |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-152] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-152] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-152] DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE › Diagnostic Procedure › 4. CHECK TCM — 2007 350Z service manual, Automatic Transmission

Perform AT-151, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
