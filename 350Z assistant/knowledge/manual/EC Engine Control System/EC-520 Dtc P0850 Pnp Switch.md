# [EC-520 to EC-527] DTC P0850 PNP SWITCH — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-520 to EC-527 (EC.pdf pages 520–527), parts group 23006, Revision: 2006 November.

In this file: Component Description (EC-520); CONSULT-III Reference Value in Data Monitor Mode (EC-520); On Board Diagnosis Logic (EC-520); DTC Confirmation Procedure (EC-520); Overall Function Check (EC-520); Wiring Diagram (EC-522); Diagnostic Procedure (EC-525).

# [EC-520] DTC P0850 PNP SWITCH › Component Description — 2007 350Z service manual, Engine Control System

When the shift position is P or N (A/T), Neutral (M/T), park/neutral position (PNP) switch is ON. ECM detects the position because the continuity of the line (the ON signal) exists.

# [EC-520] DTC P0850 PNP SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| P/N POSI SW | • Ignition switch: ON | Shift lever: P or N (A/T), Neutral (M/T) position | ON |
| P/N POSI SW | • Ignition switch: ON | Shift lever: Except above position | OFF |

# [EC-520] DTC P0850 PNP SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0850 0850 | Park/neutral position switch | The signal of the park/neutral position (PNP) switch is not changed in the process of engine starting and driving. | • Harness or connectors [The park/neutral position (PNP) switch circuit is open or shorted.] • Park/neutral position (PNP) switch • TCM (A/T models) |

# [EC-520] DTC P0850 PNP SWITCH › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “P/N POSI SW” in “DATA MONITOR” mode with CONSULT-III. Then check the “P/N POSI SW” signal under the following conditions.

| Position (Shift lever) | Known-good signal |
|---|---|
| N or P position (A/T) Neutral position (M/T) | ON |
| Except above position | OFF |

    If NG, go to EC-525, "Diagnostic Procedure" . If OK, go to following steps.
3. Select “DATA MONITOR” mode with CONSULT-III.
4. Start engine and warm it up to normal operating temperature.
5. Maintain the following conditions for at least 60 consecutive seconds.
|  |  |
|---|---|
| ENG SPEED | 1,400 - 6375 rpm |
| COOLAN TEMP/S | More than 70°C (158°F) |
| B/FUEL SCHDL | 2.0 - 31.8 msec |
| VHCL SPEED SE | More than 64 km/h (40 MPH) |
| Shift lever | Suitable position |

6. Check 1st trip DTC.
7. If 1st trip DTC is detected, go to EC-525, "Diagnostic Procedure" .

# [EC-520] DTC P0850 PNP SWITCH › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the park/neutral position (PNP) switch circuit. During this check, a 1st trip DTC might not be confirmed.

# [EC-521] DTC P0850 PNP SWITCH › Overall Function Check › WITH GST — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check voltage between ECM terminal 109 (PNP switch signal) and ground under the following conditions.
[Figure MBIB0015E. Text in the figure: CONNECT; H.S.; ECM; CONNECTOR; 109.]

| Condition (Shift lever) | Voltage V (Known-good data) |
|---|---|
| P or N position (A/T) Neutral position (M/T) | Approx. 0 |
| Except above position | BATTERY VOLTAGE (11 - 14V) |

3. If NG, go to EC-525, "Diagnostic Procedure" .

# [EC-522] DTC P0850 PNP SWITCH › Wiring Diagram › A/T MODELS — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1654E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PNP/SW-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ECM; M71; NEUT-H; 109; BR; M72; 21H; F102; GY/R; TO SC-START; TCM; A/T; START; (TRANSMISSION; ASSEMBLY; -RLY; CONTROL; F6; MODULE); F502; REFER TO THE FOLLOWING.; 97; 101; 105109; 113; 117; 121; 125; -SUPER MULTIPLE; 98; 102; 106; 110; 114; 118; 122; 126; JUNCTION (SMJ); 99; 103; 107; 111;
[Wiring diagram TBWT1654E, text continued: 115; 119; 123; 127; H.S.; 10; 100104 108 112 116; 120; 124; 128; GY; 56; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [EC-523] DTC P0850 PNP SWITCH › Wiring Diagram › A/T MODELS (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 109 | BR | PNP switch | [Ignition switch: ON] • Shift lever: P or N position | BATTERY VOLTAGE (11 - 14V) |
| 109 | BR | PNP switch | [Ignition switch: ON] • Shift lever: Except above position | 0V |

# [EC-525] DTC P0850 PNP SWITCH › Diagnostic Procedure — 2007 350Z service manual, Engine Control System

**A/T MODELS**

# [EC-525] DTC P0850 PNP SWITCH › Diagnostic Procedure › 1. CHECK DTC WITH TCM — 2007 350Z service manual, Engine Control System

Refer to AT-37, "OBD-II Diagnostic Trouble Code (DTC)" . OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace.

# [EC-525] DTC P0850 PNP SWITCH › Diagnostic Procedure › 2. CHECK STARTING SYSTEM — 2007 350Z service manual, Engine Control System

Turn ignition switch OFF, then turn it to START.
**Does starter motor operate?**
Yes or No
  Yes    >> GO TO 3.
  No    >> Refer to SC-8, "STARTING SYSTEM" .

# [EC-525] DTC P0850 PNP SWITCH › Diagnostic Procedure › 3. CHECK PNP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect A/T assembly harness connector.
3. Disconnect ECM harness connector.
4. Check harness continuity between A/T assembly terminal 9 and ECM terminal 109. Refer to Wiring Diagram.
        **Continuity should exist.**
5. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-525] DTC P0850 PNP SWITCH › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors F102, M72
• Harness for open or short between A/T assembly and ECM.
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-526] DTC P0850 PNP SWITCH › Diagnostic Procedure › 5. CHECK PNP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT-II — 2007 350Z service manual, Engine Control System

1. Check harness continuity between A/T assembly terminal 9 and TCM terminal 8. Refer to AT-97, "DTC P0615 START SIGNAL CIRCUIT" .
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair open circuit or short to ground or short to power in harness connectors.

# [EC-526] DTC P0850 PNP SWITCH › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
**M/T MODELS**

# [EC-526] DTC P0850 PNP SWITCH › Diagnostic Procedure › 1. CHECK PNP SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect park/neutral position (PNP) switch harness connector.
3. Turn ignition switch ON.
4. Check the voltage between PNP switch terminal 2 and ground with CONSULT-III or tester.
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3
  NG    >> GO TO 2.

# [EC-526] DTC P0850 PNP SWITCH › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connector E10, F1
• 10A fuse
• IPDM harness connector E7
• Harness for open or short between ECM and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-526] DTC P0850 PNP SWITCH › Diagnostic Procedure › 3. CHECK PNP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 109 and PNP switch terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-527] DTC P0850 PNP SWITCH › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connector F102, M72
• Harness for open or short between PNP switch and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-527] DTC P0850 PNP SWITCH › Diagnostic Procedure › 5. CHECK PNP SWITCH — 2007 350Z service manual, Engine Control System

Refer to MT-11, "PARK/NEUTRAL POSITION SWITCH" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace PNP switch.

# [EC-527] DTC P0850 PNP SWITCH › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R.
  NG    >> Repair open dircuit or short to ground or short to power in harness or connectors.
