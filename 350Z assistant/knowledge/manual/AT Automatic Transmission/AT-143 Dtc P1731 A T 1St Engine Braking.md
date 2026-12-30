# [AT-143 to AT-144] DTC P1731 A/T 1ST ENGINE BRAKING — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-143 to AT-144 (AT.pdf pages 143–144), parts group 00000, Revision: 2006 November.

In this file: Description (AT-143); CONSULT-III Reference Value (AT-143); On Board Diagnosis Logic (AT-143); Possible Cause (AT-143); DTC Confirmation Procedure (AT-143); Diagnostic Procedure (AT-144).

# [AT-143] DTC P1731 A/T 1ST ENGINE BRAKING › Description — 2007 350Z service manual, Automatic Transmission

Fail-safe function to prevent sudden decrease in speed by engine brake other than at M1  position.

# [AT-143] DTC P1731 A/T 1ST ENGINE BRAKING › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |
| ATF PRES SW 2 | Low coast brake engaged. Refer to AT-19 . | ON |
| ATF PRES SW 2 | Low coast brake disengaged. Refer to AT-19 . | OFF |

# [AT-143] DTC P1731 A/T 1ST ENGINE BRAKING › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is not an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1731 A/T 1ST E/BRAKING” with CONSULT-III or 13th judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM does not receive the proper voltage signal from the sensor.
– When TCM monitors each ATF pressure switch and solenoid monitor value, and detects as irregular when engine brake of 1st gear acts other than at M1 position.

# [AT-143] DTC P1731 A/T 1ST ENGINE BRAKING › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (The sensor circuit is open or shorted.)
• Low coast brake solenoid valve
• ATF pressure switch 2

# [AT-143] DTC P1731 A/T 1ST ENGINE BRAKING › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously preformed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “ENGINE SPEED”, “MANU MODE SW” and “GEAR”.
3. Touch “START”.
4. Start engine.
5. Drive vehicle and maintain the following conditions for at least 2 consecutive seconds.
    **ENGINE SPEED: 1,200 rpm MANU MODE SW: ON GEAR: “1” position**
6. If DTC is detected, go to AT-144, "Diagnostic Procedure" .

# [AT-144] DTC P1731 A/T 1ST ENGINE BRAKING › Diagnostic Procedure › 1. CHECK INPUT SIGNALS — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Drive vehicle in the “M” position (1st gear), and confirm the ON/OFF actuation of “ATF PRES SW 2” and “ON OFF SOL”.

| Item name | Condition | Display value |
|---|---|---|
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |
| ATF PRES SW 2 | Low coast brake engaged. Refer to AT-19 . | ON |
| ATF PRES SW 2 | Low coast brake disengaged. Refer to AT-19 . | OFF |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-144] DTC P1731 A/T 1ST ENGINE BRAKING › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-144] DTC P1731 A/T 1ST ENGINE BRAKING › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-144] DTC P1731 A/T 1ST ENGINE BRAKING › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-143, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
