# [EC-671 to EC-680] ASCD BRAKE SWITCH — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-671 to EC-680 (EC.pdf pages 671–680), parts group 25320, Revision: 2006 November. Part 1 of 2 of the topic “ASCD BRAKE SWITCH”.

In this file: Component Description (EC-671); CONSULT-III Reference Value in Data Monitor Mode (EC-671); Wiring Diagram (EC-672); Diagnostic Procedure (EC-675).

# [EC-671] ASCD BRAKE SWITCH › Component Description — 2007 350Z service manual, Engine Control System

When the brake pedal is depressed, ASCD brake switch is turned OFF and stop lamp switch is turned ON. ECM detects the state of the brake pedal by this input of two kinds (ON/OFF signal). Refer to EC-30, "AUTOMATIC SPEED CONTROL DEVICE (ASCD)" for the ASCD function.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]

# [EC-671] ASCD BRAKE SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Fully released (A/T) • Brake pedal and clutch pedal: Fully released (M/T) | ON |
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Slightly depressed (A/T) • Brake pedal and/or clutch pedal: Slightly depressed (M/T) | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Fully released | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Slightly depressed | ON |

# [EC-672] ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1675E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ASCBOF-01; IGNITION SWITCH; BATTERY; ON OR START; FUSE BLOCK; REFER TO PG-POWER.; 10A; 12; (J/B); 20; E101; 8C; 1C; R/Y; Y/G; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; STOP; LAMP; BRAKE; ASCD; DEPRESSED; SWITCH; RELEASED; E111; E110; P/L; B/R; E108; 42G; M15; 3G; L/OR; 122; 126; BNCSW; ECM; M71; REFER TO THE FOLLOWING.; 97; 101; 105109; 113117; 121; 125;

# [EC-672] ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1675E, text continued: -SUPER MULTIPLE; 98; 102; 106; 110; 114; 118; JUNCTION (SMJ); 99; 103; 107; 111; 115; 119; 123; 127; H.S.; -FUSE BLOCK-JUNCTION; 100104 108 112 116; 120; 124; 128; GY; BR; BOX (J/B).]

# [EC-673] ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Fully released | 0V |
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Slightly depressed | BATTERY VOLTAGE (11 - 14V) |
| 126 | L/OR | ASCD brake switch | [Ignition switch: ON] • Brake pedal: Slightly depressed | 0V |
| 126 | L/OR | ASCD brake switch | [Ignition switch: ON] • Brake pedal: Fully released | BATTERY VOLTAGE (11 - 14V) |

# [EC-675] ASCD BRAKE SWITCH › Diagnostic Procedure — 2007 350Z service manual, Engine Control System

**A/T MODELS**

# [EC-675] ASCD BRAKE SWITCH › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION-I — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “BRAKE SW1” in “DATA MONITOR” mode with CONSULT-III.
3. Check “BRAKE SW1” indication under the following conditions.

| CONDITION | INDICATION |
|---|---|
| Brake pedal: Slightly depressed | OFF |
| Brake pedal: Fully released | ON |

  **Without CONSULT-III**
1. Turn ignition switch ON.
2. Check voltage between ECM terminal 126 and ground under the following conditions.
[Figure PBIB3577E. Text in the figure: H.S.; 126.]

| CONDITION | VOLTAGE |
|---|---|
| Brake pedal: Slightly depressed | Approximately 0V |
| Brake pedal: Fully released | Battery voltage |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.

# [EC-676] ASCD BRAKE SWITCH › Diagnostic Procedure › 2. CHECK ASCD BRAKE SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD brake switch harness connector.
[Figure PBIB1089E. Text in the figure: Stop lamp switch; ASCD brake switch; Brake pedal.]
3. Turn ignition switch ON.
4. Check voltage between ASCD brake switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0857E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-676] ASCD BRAKE SWITCH › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between ASCD brake switch and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-676] ASCD BRAKE SWITCH › Diagnostic Procedure › 4. CHECK ASCD BRAKE SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 126 and ASCD brake switch terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-676] ASCD BRAKE SWITCH › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and ASCD brake switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-677] ASCD BRAKE SWITCH › Diagnostic Procedure › 6. CHECK ASCD BRAKE SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-680, "Component Inspection" OK or NG
  OK    >> GO TO 7.
  NG    >> Replace ASCD brake switch.

# [EC-677] ASCD BRAKE SWITCH › Diagnostic Procedure › 7. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
**M/T MODELS**

# [EC-677] ASCD BRAKE SWITCH › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION-I — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “BRAKE SW1” in “DATA MONITOR” mode with CONSULT-III.
3. Check “BRAKE SW1” indication under the following conditions.

| CONDITION | INDICATION |
|---|---|
| Brake pedal and/or clutch pedal: Slightly depressed | OFF |
| Brake pedal and clutch pedal: Fully released | ON |

  **Without CONSULT-III**
1. Turn ignition switch ON.
2. Check voltage between ECM terminal 126 and ground under the following conditions.
[Figure PBIB3577E. Text in the figure: H.S.; 126.]

| CONDITION | VOLTAGE |
|---|---|
| Brake pedal and/or clutch pedal: Slightly depressed | Approximately 0V |
| Brake pedal and clutch pedal: Fully released | Battery voltage |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.

# [EC-678] ASCD BRAKE SWITCH › Diagnostic Procedure › 2. CHECK ASCD BRAKE SWITCH CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD clutch switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Turn ignition switch ON.
4. Check voltage between ASCD clutch switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0799E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 3.

# [EC-678] ASCD BRAKE SWITCH › Diagnostic Procedure › 3. CHECK ASCD BRAKE SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD brake switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Turn ignition switch ON.
4. Check voltage between ASCD brake switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0857E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between ASCD brake switch and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 5. CHECK ASCD BRAKE SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between ASCD brake switch terminal 2 and ASCD clutch switch terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 6. CHECK ASCD BRAKE SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-680, "Component Inspection" OK or NG
  OK    >> GO TO 10.
  NG    >> Replace ASCD brake switch.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 7. CHECK ASCD CLUTCH SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ASCD clutch switch terminal 2 and ECM terminal 126. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 8.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 8. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and ASCD clutch switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-679] ASCD BRAKE SWITCH › Diagnostic Procedure › 9. CHECK ASCD CLUTCH SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-680, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> Replace ASCD clutch switch.

# [EC-680] ASCD BRAKE SWITCH › Diagnostic Procedure › 10. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
