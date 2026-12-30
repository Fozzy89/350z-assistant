# [EC-610 to EC-623] DTC P1572 ASCD BRAKE SWITCH — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-610 to EC-623 (EC.pdf pages 610–623), parts group 25320, Revision: 2006 November. Part 1 of 2 of the topic “DTC P1572 ASCD BRAKE SWITCH”.

In this file: Component Description (EC-610); CONSULT-III Reference Value in Data Monitor Mode (EC-610); On Board Diagnosis Logic (EC-610); DTC Confirmation Procedure (EC-611); Wiring Diagram (EC-612); Diagnostic Procedure (EC-615).

# [EC-610] DTC P1572 ASCD BRAKE SWITCH › Component Description — 2007 350Z service manual, Engine Control System

When the brake pedal is depressed, ASCD brake switch is turned OFF and stop lamp switch is turned ON. ECM detects the state of the brake pedal by this input of two kinds (ON/OFF signal). Refer to EC-30, "AUTOMATIC SPEED CONTROL DEVICE (ASCD)" for the ASCD function.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]

# [EC-610] DTC P1572 ASCD BRAKE SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Fully released (A/T) • Brake pedal and clutch pedal: Fully released (M/T) | ON |
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Slightly depressed (A/T) • Brake pedal and/or clutch pedal: Slightly depressed (M/T) | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Fully released | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Slightly depressed | ON |

# [EC-610] DTC P1572 ASCD BRAKE SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

• This self-diagnosis has the one trip detection logic.
• The MIL will not light up for this self-diagnosis.
**NOTE:**
• If DTC P1572 is displayed with DTC P0605, first perform the trouble diagnosis for DTC P0605. Refer to EC-512, "DTC P0605 ECM".
• This self-diagnosis has the one trip detection logic. When malfunction A is detected, DTC is not stored in ECM memory. And in that case, 1st trip DTC and 1st trip freeze frame data are displayed. 1st trip DTC is erased when ignition switch OFF. And even when malfunction A is detected in two consecutive trips, DTC is not stored in ECM memory.

# [EC-610] DTC P1572 ASCD BRAKE SWITCH › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble Diagnosis Name | DTC Detecting Condition |  | Possible Cause |
|---|---|---|---|---|
|  |  | A) | When the vehicle speed is above 30km/h (19 MPH), ON signals from the stop lamp switch and the ASCD brake switch are sent to ECM at the same time. | • Harness or connectors (The stop lamp switch circuit is shorted.) • Harness or connectors (The ASCD brake switch circuit is shorted.) |

          • Harness or connectors (The ASCD clutch switch circuit is shorted.) (M/T models)
P1572    ASCD brake switch    • Stop lamp switch
1572
          ASCD brake switch signal is not sent to    • ASCD brake switch
          B) ECM for extremely long time while the vehi- • ASCD clutch switch (M/T models)
          cle is driving    •
          Incorrect stop lamp switch installation
          • Incorrect ASCD brake switch installation
          • Incorrect ASCD clutch switch installation (M/T models)
          • ECM

# [EC-611] DTC P1572 ASCD BRAKE SWITCH › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
• Procedure for malfunction B is not described here. It takes extremely long time to complete procedure for malfunction B. By performing procedure for malfunction A, the incident that causes malfunction B can be detected.
**TESTING CONDITION: Steps 4 and 5 may be conducted with the drive wheels lifted in the shop or by driving the vehicle. If a road test is expected to be easier, it is unnecessary to lift the vehicle.**

# [EC-611] DTC P1572 ASCD BRAKE SWITCH › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Start engine (VDC switch or TCS switch OFF).
2. Select “DATA MONITOR” mode with CONSULT-III.
3. Press MAIN switch and make sure that CRUISE indicator lights up.
4. Drive the vehicle for at least 5 consecutive seconds under the following condition.

| VHCL SPEED SE | More than 30 km/h (19 MPH) |
|---|---|
| Shift lever | Suitable position |

5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-615, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to the following step.
7. Drive the vehicle for at least 5 consecutive seconds under the following condition.

| VHCL SPEED SE | More than 30 km/h (19 MPH) |
|---|---|
| Shift lever | Suitable position |
| Driving location | Depress the brake pedal for more than five seconds so as not to come off from the above-mentioned vehicle speed. |

8. Check 1st trip DTC.
9. If 1st trip DTC is detected, go to EC-615, "Diagnostic Procedure" .

# [EC-611] DTC P1572 ASCD BRAKE SWITCH › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-612] DTC P1572 ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1661E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ASC/BS-01; IGNITION SWITCH; BATTERY; ON OR START; FUSE BLOCK; REFER TO PG-POWER.; 10A; (J/B); 20; 12; E101; 8C; 1C; R/Y; Y/G; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; STOP; LAMP; BRAKE; ASCD; DEPRESSED; SWITCH; RELEASED; E111; E110; P/L; B/R; E108; 42G; M15; 3G; L/OR; 122; 126; BNCSW; ECM; M71; REFER TO THE FOLLOWING.; 97; 101; 105109; 113117; 121; 125;

# [EC-612] DTC P1572 ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1661E, text continued: -SUPER MULTIPLE; 98; 102; 106; 110; 114; 118; JUNCTION (SMJ); 99; 103; 107; 111; 115; 119; 123; 127; H.S.; -FUSE BLOCK-JUNCTION; 100104 108 112 116; 120; 124; 128; GY; BR; BOX (J/B).]

# [EC-613] DTC P1572 ASCD BRAKE SWITCH › Wiring Diagram › A/T MODELS (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Fully released | 0V |
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Slightly depressed | BATTERY VOLTAGE (11 - 14V) |
| 126 | L/OR | ASCD brake switch | [Ignition switch: ON] • Brake pedal: Slightly depressed | 0V |
| 126 | L/OR | ASCD brake switch | [Ignition switch: ON] • Brake pedal: Fully released | BATTERY VOLTAGE (11 - 14V) |

# [EC-615] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure — 2007 350Z service manual, Engine Control System

**A/T MODELS**

# [EC-615] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION-I — 2007 350Z service manual, Engine Control System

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
  OK    >> GO TO 2.
  NG    >> GO TO 3.

# [EC-616] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 2. CHECK OVERALL FUNCTION-II — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Select “BRAKE SW2” in “DATA MONITOR” mode with CONSULT-III.
2. Check “BRAKE SW2” indication under the following conditions.

| CONDITION | INDICATION |
|---|---|
| Brake pedal: Fully released | OFF |
| Brake pedal: Slightly depressed | ON |

  **Without CONSULT-III**
Check voltage between ECM terminal 122 and ground under the following conditions.
[Figure PBIB3578E. Text in the figure: H.S.; 122.]

| CONDITION | VOLTAGE |
|---|---|
| Brake pedal: Fully released | Approximately 0V |
| Brake pedal: Slightly depressed | Battery voltage |

OK or NG
  OK    >> GO TO 13.
  NG    >> GO TO 8.

# [EC-616] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 3. CHECK ASCD BRAKE SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD brake switch harness connector.
[Figure PBIB1089E. Text in the figure: Stop lamp switch; ASCD brake switch; Brake pedal.]
3. Turn ignition switch ON.
4. Check voltage between ASCD brake switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0857E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-617] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between ASCD brake switch and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-617] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 5. CHECK ASCD BRAKE SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 126 and ASCD brake switch terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 6.

# [EC-617] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 6. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and ASCD brake switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-617] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 7. CHECK ASCD BRAKE SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-624, "Component Inspection" OK or NG
  OK    >> GO TO 13.
  NG    >> Replace ASCD brake switch.

# [EC-618] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 8. CHECK STOP LAMP SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect stop lamp switch harness connector.
[Figure PBIB1089E. Text in the figure: Stop lamp switch; ASCD brake switch; Brake pedal.]
3. Check voltage between stop lamp switch terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB2309E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 9.

# [EC-618] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 9. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between stop lamp switch and battery
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-618] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 10. CHECK STOP LAMP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Check harness continuity between ECM terminal 122 and stop lamp switch terminal 4. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 11.

# [EC-618] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 11. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and stop lamp switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-619] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 12. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-624, "Component Inspection" OK or NG
  OK    >> GO TO 13.
  NG    >> Replace stop lamp switch.

# [EC-619] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 13. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
**M/T MODELS**

# [EC-619] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION-I — 2007 350Z service manual, Engine Control System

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
  OK    >> GO TO 2.
  NG    >> GO TO 3.

# [EC-620] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 2. CHECK OVERALL FUNCTION-II — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Select “BRAKE SW2” in “DATA MONITOR” mode with CONSULT-III.
2. Check “BRAKE SW2” indication under the following conditions.

| CONDITION | INDICATION |
|---|---|
| Brake pedal: Fully released | OFF |
| Brake pedal: Slightly depressed | ON |

  **Without CONSULT-III**
Check voltage between ECM terminal 122 and ground under the following conditions.
[Figure PBIB3578E. Text in the figure: H.S.; 122.]

| CONDITION | VOLTAGE |
|---|---|
| Brake pedal: Fully released | Approximately 0V |
| Brake pedal: Slightly depressed | Battery voltage |

OK or NG
  OK    >> GO TO 16.
  NG    >> GO TO 11.

# [EC-620] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 3. CHECK ASCD BRAKE SWITCH CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD clutch switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Turn ignition switch ON.
4. Check voltage between ASCD clutch switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0799E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 4.

# [EC-621] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 4. CHECK ASCD BRAKE SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ASCD brake switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Turn ignition switch ON.
4. Check voltage between ASCD brake switch terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0857E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-621] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between ASCD brake switch and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-621] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 6. CHECK ASCD BRAKE SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between ASCD brake switch terminal 2 and ASCD clutch switch terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-621] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 7. CHECK ASCD BRAKE SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-624, "Component Inspection" OK or NG
  OK    >> GO TO 16.
  NG    >> Replace ASCD brake switch.

# [EC-622] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 8. CHECK ASCD CLUTCH SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ASCD clutch switch terminal 2 and ECM terminal 126. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 9.

# [EC-622] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 9. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and ASCD clutch switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-622] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 10. CHECK ASCD CLUTCH SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-624, "Component Inspection" . OK or NG
  OK    >> GO TO 16.
  NG    >> Replace ASCD clutch switch.

# [EC-622] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 11. CHECK STOP LAMP SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect stop lamp switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Check voltage between stop lamp switch terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB2309E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 13.
  NG    >> GO TO 12.

# [EC-623] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 12. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuse block (J/B) connector E101
• 10A fuse
• Harness for open or short between stop lamp switch and battery
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-623] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 13. CHECK STOP LAMP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Check harness continuity between ECM terminal 122 and stop lamp switch terminal 4. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 15.
  NG    >> GO TO 14.

# [EC-623] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 14. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and stop lamp switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-623] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 15. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-624, "Component Inspection" OK or NG
  OK    >> GO TO 16.
  NG    >> Replace stop lamp switch.

# [EC-623] DTC P1572 ASCD BRAKE SWITCH › Diagnostic Procedure › 16. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
