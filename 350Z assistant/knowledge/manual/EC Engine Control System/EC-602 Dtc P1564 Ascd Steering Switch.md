# [EC-602 to EC-609] DTC P1564 ASCD STEERING SWITCH — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-602 to EC-609 (EC.pdf pages 602–609), parts group 25551, Revision: 2006 November.

In this file: Component Description (EC-602); CONSULT-III Reference Value in Data Monitor Mode (EC-602); On Board Diagnosis Logic (EC-602); DTC Confirmation Procedure (EC-603); Wiring Diagram (EC-604); Diagnostic Procedure (EC-606); Component Inspection (EC-609).

# [EC-602] DTC P1564 ASCD STEERING SWITCH › Component Description — 2007 350Z service manual, Engine Control System

ASCD steering switch has variant values of electrical resistance for each button. ECM reads voltage variation of switch, and determines which button is operated.
[Figure PBIB3497E. Text in the figure: ACCEL/RES; COAST/SET; CANCEL; ON·OFF.]
  1. ASCD steering switch    2. RESUME/ACCELERATE switch    3. SET/COAST switch
  4. CANCEL switch    5. MAIN switch
Refer to EC-30, "AUTOMATIC SPEED CONTROL DEVICE (ASCD)"  for the ASCD function.

# [EC-602] DTC P1564 ASCD STEERING SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| MAIN SW | • Ignition switch: ON | MAIN switch: Pressed | ON |
| MAIN SW | • Ignition switch: ON | MAIN switch: Released | OFF |
| CANCEL SW | • Ignition switch: ON | CANCEL switch: Pressed | ON |
| CANCEL SW | • Ignition switch: ON | CANCEL switch: Released | OFF |
| RESUME/ACC SW | • Ignition switch: ON | RESUME/ACCELERATE switch: Pressed | ON |
| RESUME/ACC SW | • Ignition switch: ON | RESUME/ACCELERATE switch: Released | OFF |
| SET SW | • Ignition switch: ON | SET/COAST switch: Pressed | ON |
| SET SW | • Ignition switch: ON | SET/COAST switch: Released | OFF |

# [EC-602] DTC P1564 ASCD STEERING SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

• This self-diagnosis has the one trip detection logic.
• The MIL will not light up for this self-diagnosis.
**NOTE:**
**If DTC P1564 is displayed with DTC P0605, first perform the trouble diagnosis for DTC P0605. Refer to EC-512, "DTC P0605 ECM".**

| DTC No. | Trouble Diagnosis Name | DTC Detecting Condition | Possible Cause |
|---|---|---|---|
| P1564 1564 | ASCD steering switch | • An excessively high voltage signal from the ASCD steering switch is sent to ECM. • ECM detects that input signal from the ASCD steering switch is out of the specified range. • ECM detects that the ASCD steering switch is stuck ON. | • Harness or connectors (The switch circuit is open or shorted.) • ASCD steering switch • ECM |

# [EC-603] DTC P1564 ASCD STEERING SWITCH › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 10 seconds.
2. Press MAIN switch for at least 10 seconds, then release it and wait at least 10 seconds.
3. Press CANCEL switch for at least 10 seconds, then release it and wait at least 10 seconds.
4. Press RESUME/ACCELERATE switch for at least 10 seconds, then release it and wait at least 10 seconds.
5. Press SET/COAST switch for at least 10 seconds, then release it and wait at least 10 seconds.
6. Check DTC.
7. If DTC is detected, go to EC-606, "Diagnostic Procedure" .

# [EC-603] DTC P1564 ASCD STEERING SWITCH › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-604] DTC P1564 ASCD STEERING SWITCH › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1660E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ASC/SW-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; OFF; ON; NO; ASCD; MAIN; CANCEL; SET/COAST; RESUME/; STEERING; SWITCH; ILLUMI-; ACCELERATE; NATION; 18; 14; 15; COMBINATION; (SPIRAL CABLE); 27; 34; 33; M23; M203; 26; R/B; R/Y; G/Y; B/Y; TO LT-ILL; 101; 108; ASCDSW; GNDA-; ECM; M71; 97; 105; 109; 113117; 121; 125; 25;

# [EC-604] DTC P1564 ASCD STEERING SWITCH › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1660E, text continued: 24; 98; 102; 106; 110; 114; 118; 122; 126; 32; 31; 2120191817161514; 99; 103; 107; 111; 115; 119; 123; 127; H.S.; GY; 100; 1041081121161; 120; 124; 128; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [EC-605] DTC P1564 ASCD STEERING SWITCH › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 101 | G/Y | ASCD steering switch | [Ignition switch: ON] • ASCD steering switch: OFF | 4V |
| 101 | G/Y | ASCD steering switch | [Ignition switch: ON] • MAIN switch: Pressed | 0V |
| 101 | G/Y | ASCD steering switch | [Ignition switch: ON] • CANCEL switch: Pressed | 1V |
| 101 | G/Y | ASCD steering switch | [Ignition switch: ON] • RESUME/ACCELERATE switch: Pressed | 3V |

# [EC-605] DTC P1564 ASCD STEERING SWITCH › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 101 | G/Y | ASCD steering switch | [Ignition switch: ON] • SET/COAST switch: Pressed | 2V |
| 108 | B/Y | Sensor ground (ASCD steering switch) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-606] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-607] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 2. CHECK ASCD STEERING SWITCH CIRCUIT — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “MAIN SW”, “RESUME/ACC SW”, “SET SW” and “CANCEL SW” in “DATA MONITOR” mode with CONSULT-III.
3. Check each item indication under the following conditions.

| Switch | Monitor item | Condition | Indication |
|---|---|---|---|
| MAIN switch | MAIN SW | Pressed | ON |
| MAIN switch | MAIN SW | Released | OFF |
| CANCEL switch | CANCEL SW | Pressed | ON |
| CANCEL switch | CANCEL SW | Released | OFF |
| RESUME/ACCELERATE switch | RESUME/ACC SW | Pressed | ON |
| RESUME/ACCELERATE switch | RESUME/ACC SW | Released | OFF |
| SET/COAST switch | SET SW | Pressed | ON |
| SET/COAST switch | SET SW | Released | OFF |

  **Without CONSULT-III**
1. Turn ignition switch ON.
2. Check voltage between ECM terminal 101 and ground with pressing each button.

# [EC-607] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 2. CHECK ASCD STEERING SWITCH CIRCUIT (continued) — 2007 350Z service manual, Engine Control System

[Figure PBIB1537E. Text in the figure: CONNECT; H.S.; ECM; CONNECTOR; 101.]

| Switch | Condition | Voltage [V] |
|---|---|---|
| MAIN switch | Pressed | Approx. 0 |
| MAIN switch | Released | Approx. 4 |
| CANCEL switch | Pressed | Approx. 1 |
| CANCEL switch | Released | Approx. 4 |
| RESUME/ACCELERATE switch | Pressed | Approx. 3 |
| RESUME/ACCELERATE switch | Released | Approx. 4 |
| SET/COAST switch | Pressed | Approx. 2 |
| SET/COAST switch | Released | Approx. 4 |

OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 3.

# [EC-607] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 3. CHECK ASCD STEERING SWITCH GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Disconnect combination switch harness connector M203.
4. Check harness continuity between combination switch terminal 15 and ECM terminal 108. Refer to Wiring Diagram.
        **Continuity should exist.**
5. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-608] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Combination switch (spiral cable)
• Harness for open and short between ECM and combination switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-608] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 5. CHECK ASCD STEERING SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 101 and combination switch terminal 14. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 6.

# [EC-608] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 6. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Combination switch (spiral cable)
• Harness for open and short between ECM and combination switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-608] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 7. CHECK ASCD STEERING SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-609, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace steering wheel.

# [EC-608] DTC P1564 ASCD STEERING SWITCH › Diagnostic Procedure › 8. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-609] DTC P1564 ASCD STEERING SWITCH › Component Inspection › ASCD STEERING SWITCH — 2007 350Z service manual, Engine Control System

1. Disconnect combination switch (spiral cable) harness connector M203.
2. Check continuity between combination switch harness connector terminals 14 and 15 with pushing each switch.
[Figure PBIB2549E. Text in the figure: DISCONNECT; T.S.; 2120191817161514.]

| Switch | Condition | Resistance [Ω] |
|---|---|---|
| MAIN switch | Pressed | Approx. 0 |
| MAIN switch | Released | Approx. 4,000 |
| CANCEL switch | Pressed | Approx. 250 |
| CANCEL switch | Released | Approx. 4,000 |
| RESUME/ACCELERATE switch | Pressed | Approx. 1,480 |
| RESUME/ACCELERATE switch | Released | Approx. 4,000 |
| SET/COAST switch | Pressed | Approx. 660 |
| SET/COAST switch | Released | Approx. 4,000 |

3. If NG, replace ASCD steering switch.
