# [AT-106 to AT-107] DTC P0717 TURBINE REVOLUTION SENSOR — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-106 to AT-107 (AT.pdf pages 106–107), parts group 31935, Revision: 2006 November.

In this file: Description (AT-106); CONSULT-III Reference Value (AT-106); On Board Diagnosis Logic (AT-106); Possible Cause (AT-106); DTC Confirmation Procedure (AT-106); Diagnostic Procedure (AT-107).

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › Description — 2007 350Z service manual, Automatic Transmission

The turbine revolution sensor detects input shaft rpm (revolutions per minute). It is located on the input side of the A/T. Monitors revolution of sensor 1 and sensor 2 for non-standard conditions.

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| TURBINE REV | During driving (lock-up ON) | Approximately matches the engine speed. |

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0717 TURBINE REV S/CIRC” with CONSULT-III or 11th judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM does not receive the proper voltage signal from the sensor.
– When TCM detects an irregularity only at position of 4th gear for turbine revolution sensor 2.

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Sensor circuit is open or shorted.)
• Turbine revolution sensor 1 and/or 2

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “VHCL/S SE-A/T”, “ACCELE POSI”, “ENGINE SPEED”, “SLCT LVR POSI” and “GEAR”.
3. Touch “START”.
4. Start engine and maintain the following conditions for at least 5 consecutive seconds.
**VHCL/S SE-A/T: 40 km/h (25 MPH) or more ACCELE POSI: More than 0.5/8 ENGINE SPEED: 1,500 rpm or more SLCT LVR POSI: “D” position GEAR (Turbine revolution sensor 1): “4” or “5” position GEAR (Turbine revolution sensor 2): All positions Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
5. If DTC is detected, go to AT-107, "Diagnostic Procedure" .

# [AT-106] DTC P0717 TURBINE REVOLUTION SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Automatic Transmission

Follow the procedure “WITH CONSULT-III”.

# [AT-107] DTC P0717 TURBINE REVOLUTION SENSOR › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Vehicle start and read out the value of “TURBINE REV”.

| Item name | Condition | Display value |
|---|---|---|
| TURBINE REV | During driving (lock-up ON) | Approximately matches the engine speed. |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [AT-107] DTC P0717 TURBINE REVOLUTION SENSOR › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-107] DTC P0717 TURBINE REVOLUTION SENSOR › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-107] DTC P0717 TURBINE REVOLUTION SENSOR › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-106, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
