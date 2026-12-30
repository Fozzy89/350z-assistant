# [AT-125 to AT-126] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-125 to AT-126 (AT.pdf pages 125–126), parts group 31940, Revision: 2006 November.

In this file: Description (AT-125); CONSULT-III Reference Value (AT-125); On Board Diagnosis Logic (AT-125); Possible Cause (AT-125); DTC Confirmation Procedure (AT-125); Diagnostic Procedure (AT-126).

# [AT-125] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Description — 2007 350Z service manual, Automatic Transmission

• Torque converter clutch solenoid valve is activated, with the gear in D4 , D5 , M2 , M3 , M4  and M5  by the TCM in response to signals sent from the vehicle speed sensor and accelerator pedal position sensor (throttle position sensor). Torque converter clutch piston operation will then be controlled.
• Lock-up operation, however, is prohibited when A/T fluid temperature is too low.
• When the accelerator pedal is depressed (less than 1.0/8) in lock-up condition, the engine speed should not change abruptly. If there is a big jump in engine speed, there is no lock-up.

# [AT-125] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| TCC SOLENOID | Lock-up is active | 0.4 – 0.6 A |

# [AT-125] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0740 TCC SOLENOID/CIRC” with CONSULT-III or 3rd judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM detects an improper voltage drop when it tries to operate the solenoid valve.
– When TCM detects as irregular by comparing target value with monitor value.

# [AT-125] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Torque converter clutch solenoid valve
• Harness or connectors (Solenoid circuit is open or shorted.)

# [AT-125] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “VHCL/S SE-A/T”, “ACCELE POSI” and “SLCT LVR POSI”.
3. Touch “START”.
4. Start engine and maintain the following conditions for at least 5 consecutive seconds.
    **VHCL/S SE-A/T: 80 km/h (50 MPH) or more ACCELE POSI: 0.5/8 – 1.0/8 SLCT LVR POSI: “D” position Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
5. If DTC is detected go to AT-126, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III”.

# [AT-126] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “TCC SOLENOID” while driving.

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| TCC SOLENOID | Lock-up is active | 0.4 – 0.6 A |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-126] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-126] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-126] DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID VALVE › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-125, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
