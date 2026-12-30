# [EC-496 to EC-497] DTC P0500 VSS — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-496 to EC-497 (EC.pdf pages 496–497), parts group 32702, Revision: 2006 November.

In this file: Description (EC-496); On Board Diagnosis Logic (EC-496); DTC Confirmation Procedure (EC-496); Overall Function Check (EC-497); Diagnostic Procedure (EC-497).

# [EC-496] DTC P0500 VSS › Description — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P0500 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC P0500 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
The vehicle speed signal is sent to the “unified meter and A/C amp”. from the VDC/TCS/ABS control unit (with VDC models) or “ABS actuator and electric unit (control unit)” (without VDC models) by CAN communication line. The unified meter and A/C amp. then sends the signal to the ECM by CAN communication line.

# [EC-496] DTC P0500 VSS › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0500 0500 | Vehicle speed sensor | The almost 0 km/h (0 MPH) signal from vehicle speed sensor is sent to ECM even when vehicle is being driven. | • Harness or connectors (The CAN communication line is open or shorted) • Harness or connectors (The vehicle speed signal circuit is open or shorted) • Wheel sensor • Unified meter and A/C amp. • VDC/TCS/ABS control unit (with VDC models) • ABS actuator and electric unit (control unit) (without VDC models) |

# [EC-496] DTC P0500 VSS › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Vehicle speed sensor | When the fail-safe system for vehicle speed sensor is activated, the cooling fan operates (High) while engine is running. |

# [EC-496] DTC P0500 VSS › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Steps 1 and 2 may be conducted with the drive wheels lifted in the shop or by driving the vehicle. If a road test is expected to be easier, it is unnecessary to lift the vehicle.**

# [EC-496] DTC P0500 VSS › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Start engine (VDC switch or TCS switch OFF).
2. Read “VHCL SPEED SE” in “DATA MONITOR” mode with CONSULT-III. The vehicle speed on CON- SULT-III should exceed 10 km/h (6 MPH) when rotating wheels with suitable gear position. If NG, go to EC-497, "Diagnostic Procedure" . If OK, go to following step.
3. Select “DATA MONITOR” mode with CONSULT-III.
4. Warm engine up to normal operating temperature.
5. Maintain the following conditions for at least 60 consecutive seconds.

|  |  |
|---|---|
| ENG SPEED | 1,800 - 6,000 rpm (A/T) 1,800 - 6,000 rpm (M/T) |
| COOLAN TEMP/S | More than 70°C (158°F) |

(NOT THE END: step 6 and the rest are on [EC-497]. Search for them before giving this procedure.)

# [EC-497] DTC P0500 VSS › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 5 come before this, on [EC-496].)

|  |  |
|---|---|
| B/FUEL SCHDL | 5.0 - 31.8 msec (A/T) 5.0 - 31.8 msec (M/T) |
| Shift lever | Except P or N position (A/T) Neutral position (M/T) |
| PW/ST SIGNAL | OFF |

6. Check 1st trip DTC.
7. If 1st trip DTC is detected, go to EC-497, "Diagnostic Procedure" .

# [EC-497] DTC P0500 VSS › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the vehicle speed sensor circuit. During this check, a 1st trip DTC might not be confirmed.
**WITH GST**
1. Lift up drive wheels.
2. Start engine.
3. Read vehicle speed sensor signal in Service $01 with GST. The vehicle speed sensor on GST should be able to exceed 10 km/h (6 MPH) when rotating wheels with suitable gear position.
4. If NG, go to EC-497, "Diagnostic Procedure" .

# [EC-497] DTC P0500 VSS › Diagnostic Procedure › 1. CHECK DTC WITH “VDC/TCS/ABS CONTROL UNIT (WITH VDC MODELS)” OR “ABS ACTUATOR — 2007 350Z service manual, Engine Control System

**AND ELECTRIC UNIT (CONTROL UNIT) (WITHOUT VDC MODELS)”**
Refer to BRC-82, "TROUBLE DIAGNOSIS"  (with VDC models) or refer to BRC-42, "TROUBLE DIAGNOSIS" (without VDC models). OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace.

# [EC-497] DTC P0500 VSS › Diagnostic Procedure › 2. CHECK DTC WITH UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Engine Control System

Refer to DI-4, "COMBINATION METERS" .
        **>> INSPECTION END**
