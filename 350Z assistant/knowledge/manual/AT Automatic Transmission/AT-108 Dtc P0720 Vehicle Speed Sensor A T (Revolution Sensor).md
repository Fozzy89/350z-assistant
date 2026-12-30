# [AT-108 to AT-112] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-108 to AT-112 (AT.pdf pages 108–112), parts group 32702, Revision: 2006 November.

In this file: Description (AT-108); CONSULT-III Reference Value (AT-108); On Board Diagnosis Logic (AT-108); Possible Cause (AT-108); DTC Confirmation Procedure (AT-108); Wiring Diagram — AT — VSSA/T (AT-110); Diagnostic Procedure (AT-111).

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Description — 2007 350Z service manual, Automatic Transmission

The revolution sensor detects the revolution of the parking gear and emits a pulse signal. The pulse signal is sent to the TCM which converts it into vehicle speed.

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| VHCL/S SE-A/T | During driving | Approximately matches the speedometer reading. |

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0720 VEH SPD SEN/CIR AT” with CONSULT-III or 1st judgment flicker without CONSULT-III is detected under the following conditions.
– When TCM does not receive the proper voltage signal from the sensor.
– After ignition switch is turned ON, irregular signal input from vehicle speed sensor MTR before the vehicle starts moving.

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Sensor circuit is open or shorted.)
• Revolution sensor
• Vehicle speed sensor MTR

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
• Always drive vehicle at a safe speed.
• Be careful not to rev engine into the red zone on the tachometer.
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.

# [AT-108] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Automatic Transmission

1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Drive vehicle and check for an increase of “VHCL/S SE-A/T” value in response to “VHCL/S SE-MTR” value. If the check result is NG, go to AT-111, "Diagnostic Procedure" . If the check result is OK, go to following step.
5. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “VHCL/S SE-A/T”, “ACCELE POSI”, “ENGINE SPEED” and “SLCT LVR POSI”.
6. Start engine and maintain the following conditions for at least 5 consecutive seconds.
    **VHCL/S SE-A/T: 30 km/h (19 MPH) or more ACCELE POSI: More than 1.0/8 SLCT LVR POSI: “D” position Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
If the check result is NG, go to AT-111, "Diagnostic Procedure" . If the check result is OK, go to following step.
7. Maintain the following conditions for at least 5 consecutive seconds.
    **ENGINE SPEED: 3,500 rpm or more ACCELE POSI: More than 1.0/8 SLCT LVR POSI: “D” position**

# [AT-109] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Automatic Transmission

(Steps 1 to 7 come before this, on [AT-108].)

**Driving location: Driving the vehicle uphill (increased engine load) will help maintain the driving conditions required for this test.**
8. If DTC is detected, go to AT-111, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III”.

# [AT-110] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Wiring Diagram — AT — VSSA/T — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWM0249E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-VSSA/T-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; REVOLUTION; SENSOR; VCC; VOUT; GND; 13; 12; 11; C1; C2; C3; PARK/; (VIN); (VOUT); (GND); NEUTRAL; POSITION; A/T; SWITCH; ASSEMBLY; F505; F506; 10; 20; 17; 16; REV SEN; VIN; TCM; (TRANSMISSION; CONTROL MODULE); F503; 11121314151617181920; 123; 56; GY; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-111] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 1. CHECK INPUT SIGNAL — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Read out the value of “VHCL/S SE-A/T” while driving. Check the value changes according to driving speed.

| Item name | Condition | Display value |
|---|---|---|
| VHCL/S SE-A/T | During driving | Approximately matches the speedometer reading. |

OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 2.

# [AT-111] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 2. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-111] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-111] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 4. CHECK SUB-HARNESS — 2007 350Z service manual, Automatic Transmission

1. Remove control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disconnect park/neutral position switch connector and TCM connector.
3. Check continuity between park/neutral position switch connector terminals and TCM connector terminals.
[Figure SCIA5458E. Text in the figure: DISCONNECT; COFF; T.S.; Park/neutral position switch; TCM connector; connector (Sub-harness side); (Sub-harness side); 89 10; 1617; 8,9,10; 16,17,20.]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| Park/neutral position switch connector | F505 | 8 | Yes |
| TCM connector | F503 | 20 | Yes |
| Park/neutral position switch connector | F505 | 9 | Yes |
| TCM connector | F503 | 17 | Yes |
| Park/neutral position switch connector | F505 | 10 | Yes |
| TCM connector | F503 | 16 | Yes |
4. If OK, check harness for short to ground and short to power.
5. Reinstall any part removed.
OK or NG
  OK    >> GO TO 5.
  NG    >> Replace open circuit or short to ground and short to power in harness or connectors.

# [AT-112] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 5. REPLACE THE REVOLUTION SENSOR AND CHECK DTC — 2007 350Z service manual, Automatic Transmission

1. Replace revolution sensor. Refer to AT-235, "Revolution Sensor" .
2. Perform AT-108, "DTC Confirmation Procedure" .
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .

# [AT-112] DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR) › Diagnostic Procedure › 6. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-108, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
