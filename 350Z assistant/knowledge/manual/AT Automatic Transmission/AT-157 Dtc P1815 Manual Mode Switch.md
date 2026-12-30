# [AT-157 to AT-161] DTC P1815 MANUAL MODE SWITCH — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-157 to AT-161 (AT.pdf pages 157–161), parts group 34901, Revision: 2006 November.

In this file: Description (AT-157); CONSULT-III Reference Value in Data Monitor Mode (AT-157); On Board Diagnosis Logic (AT-157); Possible Cause (AT-157); DTC Confirmation Procedure (AT-157); Wiring Diagram — AT — MMSW (AT-158); Diagnostic Procedure (AT-160); Component Inspection (AT-161).

# [AT-157] DTC P1815 MANUAL MODE SWITCH › Description — 2007 350Z service manual, Automatic Transmission

Manual mode switch is installed in A/T device. It sends manual mode switch, shift up and shift down switch signals to TCM. TCM sends the switch signals to unified meter and A/C amp. By CAN communication line. Then manual mode switch position is indicated on the A/T position indicator. For inspection, refer to AT-168, "A/T INDICATOR CIRCUIT" .

# [AT-157] DTC P1815 MANUAL MODE SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display Value |
|---|---|---|
| MANU MODE SW | Manual shift gate position (neutral) | ON |
| MANU MODE SW | Other than the above | OFF |
| NON M-MODE SW | Manual shift gate position | OFF |
| NON M-MODE SW | Other than the above | ON |
| UP SW LEVER | Selector lever: + side | ON |
| UP SW LEVER | Other than the above | OFF |
| DOWN SW LEVER | Selector lever: - side | ON |
| DOWN SW LEVER | Other than the above | OFF |

# [AT-157] DTC P1815 MANUAL MODE SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is not an OBD-II self-diagnostic item.
• Diagnostic trouble code “P1815 MANU MODE SW/CIRC” with CONSULT-III is detected when TCM monitors Manual mode, Non manual mode, Up or Down switch signal, and detects as irregular when impossible input pattern occurs 1 second or more.

# [AT-157] DTC P1815 MANUAL MODE SWITCH › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (These switches circuit is open or shorted.)
• Manual mode select switch (Into control device)
• Manual mode position select switch (Into control device)

# [AT-157] DTC P1815 MANUAL MODE SWITCH › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Start engine.
4. Move selector lever to “M” position.
5. Drive vehicle and maintain the following conditions for at least 2 consecutive seconds.
    **MANU MODE SW: ON**
6. If DTC is detected, go to AT-160, "Diagnostic Procedure" .

# [AT-158] DTC P1815 MANUAL MODE SWITCH › Wiring Diagram — AT — MMSW — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0439E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-MMSW-01; IGNITION SWITCH; BATTERY; ON OR START; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; FUSE BLOCK; REFER TO PG-POWER.; :DATA LINE; 10A; (J/B); 19; 12; M4; 8A; 2A; R/W; Y/G; NEXT PAGE; 22; BATT; IGN; UNIFIED; METER AND; MANUAL SHIFT; A/C AMP.; CAN-H; CAN-L; UP SW; SHIFT; MODE DOWN; SW; MODE SW; AUTO; M48; M49; 11; 14; 13; G/R; W/R; PU; G/OR; R/L; TO LT-ILL;

# [AT-158] DTC P1815 MANUAL MODE SWITCH › Wiring Diagram — AT — MMSW (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0439E, text continued: TO; LAN-CAN; 10; A/T; DEVICE; 25H; M72; 24H; UP; DOWN; MANUAL; M47; F102; MODE; POSITION SELECT; SELECT; ILLUMINATION; SWITCH; R/Y; BR; L/Y; TCM; ASSEMBLY; (TRANSMISSION; F6; MODULE); CONTROL; F502; M66; M30; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); 21; 23; 24; 25; 26; 27; 28; 15; 16; 17;
[Wiring diagram TCWT0439E, text continued: 18; 20; GY; 29; 30; 31; 32; 33; 34; 35; 36; H.S.; 123; 456; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-159] DTC P1815 MANUAL MODE SWITCH › Wiring Diagram — AT — MMSW (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWM0263E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-MMSW-02; I: DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; IGNITION SWITCH; ON OR START; 10A; FUSE BLOCK; REFER TO; 14; (J/B); PG-POWER.; M4; 5A; G/Y; PRECEDING; PAGE; R/W; R/G; L/OR; 19; 22; 21; 24; 23; RX (COMB; METER); TX (COMB; MÈTER); UNIFIED; METER AND; A/C AMP.; UNIFIED METER CONTROL UNIT; COMBINATION; GND; M48; M49; (WITH A/T INDICATOR); METER; MM19; (POWER); 29; 30; 10; 11; 12;
[Wiring diagram TCWM0263E, text continued: M66; M30; REFER TO THE FOLLOWING.; -FUSE BLOCK-JUNCTION; 2423; 20; 18; 17; 16; 15; 13; M19; BOX (J/B); 25; 26; 27; 28; 31; 32; 33; 34; 35; 36; H.S.; GY.]

# [AT-160] DTC P1815 MANUAL MODE SWITCH › Wiring Diagram — AT — MMSW (continued) — 2007 350Z service manual, Automatic Transmission

TCM terminals and data are reference value. Measured between each terminal and ground.

| Terminal | Wire color | Item | Condition | Data (Approx.) |
|---|---|---|---|---|
| 3 | L | CAN-H | — | — |
| 8 | P | CAN-L | — | — |

# [AT-160] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-160] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 2. CHECK MANUAL MODE SWITCH CIRCUIT — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Read out ON/OFF switching action of “MANU MODE SW”, “NON M-MODE SW”, “UP SW LEVER”, “DOWN SW LEVER”.

| Item name | Condition | Display Value |
|---|---|---|
| MANU MODE SW | Manual shift gate position (neutral) | ON |
| MANU MODE SW | Other than the above | OFF |
| NON M-MODE SW | Manual shift gate position | OFF |
| NON M-MODE SW | Other than the above | ON |
| UP SW LEVER | selector lever: +side | ON |
| UP SW LEVER | Other than the above | OFF |
| DOWN SW LEVER | selector lever: -side | ON |
| DOWN SW LEVER | Other than the above | OFF |

  **Without CONSULT-III**

# [AT-160] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 2. CHECK MANUAL MODE SWITCH CIRCUIT (continued) — 2007 350Z service manual, Automatic Transmission

Drive vehicle in the manual mode, and confirm that the actual gear position and the meter's indication of the position mutually coincide when the selector lever is shifted to the “+ (up)” or “- (down)” side (1st ⇔ 5th gear). OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [AT-160] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check the following.
• Manual mode switch. Refer to AT-161, "Component Inspection" .
• Pin terminals for damage or loose connection with harness connector.
• Open circuit or short to ground or short to power in harness or connector for A/T device (manual mode switch).
• Unified meter and A/C amp. Refer to DI-44, "UNIFIED METER AND A/C AMP" .
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-161] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 4. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-157, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 5.

# [AT-161] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 5. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace damaged parts.

# [AT-161] DTC P1815 MANUAL MODE SWITCH › Diagnostic Procedure › 6. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-161] DTC P1815 MANUAL MODE SWITCH › Component Inspection › MANUAL MODE SWITCH — 2007 350Z service manual, Automatic Transmission

Check continuity between terminals.
[Figure SCIA2112E. Text in the figure: DISCONNECT; T.S.; A/T device harness connector; 6,7,8,10.]

| Item | Position | Connector | Terminal | Continuity |
|---|---|---|---|---|
| Manual mode select switch | Auto | M47 | 9 – 10 | Yes |
| Manual mode select switch | Manual | M47 | 6 – 9 | Yes |
| Manual mode position select switch | UP | M47 | 8 – 9 | Yes |
| Manual mode position select switch | DOWN | M47 | 7 – 9 | Yes |
