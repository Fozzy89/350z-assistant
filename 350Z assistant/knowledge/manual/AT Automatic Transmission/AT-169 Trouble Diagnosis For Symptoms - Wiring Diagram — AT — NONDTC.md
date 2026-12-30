# [AT-169 to AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS — Wiring Diagram — AT — NONDTC — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-169 to AT-176 (AT.pdf pages 169–176), parts group 00007, Revision: 2006 November. Part 1 of 6 of the topic “TROUBLE DIAGNOSIS FOR SYMPTOMS”.

In this file: Wiring Diagram — AT — NONDTC (AT-169); A/T Check Indicator Lamp Does Not Come On (AT-172); Engine Cannot Be Started in “P” or “N” Position (AT-173); In “P” Position, Vehicle Moves When Pushed (AT-173); In “N” Position, Vehicle Moves (AT-174); Large Shock (“N” to “D” Position) (AT-175).

# [AT-169] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0441E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-NONDTC-01; IGNITION SWITCH; ON OR START; : DETECTABLE LINE FOR DTC; 10A; FUSE BLOCK; REFER TO PG-POWER.; : NON-DETECTABLE LINE FOR DTC; 14; (J/B); :DATA LINE; M4; 5A; G/Y; 23; A/T CHECK; COMBINATION; METER; UNIFIED METER CONTROL UNIT; M19; 10; 11; 12; 22; 21; L/OR; R/G; TX; RX; 19; (COMB; UNIFIED; METER); METER AND; A/C AMP.; M48; CAN-H; CAN-L; TO LAN-CAN; 25H; M72; 24H; F102; BR; L/Y;

# [AT-169] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0441E, text continued: A/T ASSEMBLY; TCM; F6; (TRANSMISSION; CONTROL; MODULE); M30; M66; F502; REFER TO THE FOLLOWING.; 1211; JUNCTION (SMJ); -SUPER MULTIPLE; 2423; 20; 18; 17; 16; 15; 1413; 1112; 13; GY; H.S.; -FUSE BLOCK-JUNCTION; BOX (J/B); 123456; 78; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-170] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0442E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-NONDTC-02; IGNITION SWITCH; BATTERY; ON OR START; IPDM E/R; (INTELLIGENT; POWER; DISTRIBUTION; REFER TO PG-POWER.; 10A; MODULE; (J/B); FUSE BLOCK; 83; 89; ROOM); ENGINE; 19; M4; 26; 25; E7; 8A; Y/R; G/Y; R/W; : DETECTABLE LINE FOR DTC; TO AT-MAIN; : NON-DETECTABLE LINE FOR DTC; Y/B; E108; 75G; 79G; M15; BACK-UP; 16; LAMP; RELAY; DATA LINK; CONNECTOR; M57; M8; OR; PU; TO LT-;

# [AT-170] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0442E, text continued: BACK/L; 23H; M72; 22H; F102; PU/W; M30; M66; A/T; REV LAMP; K-LINE; TCM; (TRANSMISSION; ASSEMBLY; RLY; CONTROL; F6; MODULE); F502; REFER TO THE FOLLOWING.; 161514131211109; 23; 22; 21; 20; 18; 17; JUNCTION (SMJ); -SUPER MULTIPLE; 76; 54321; 32; 31; 30; 29; 2827; 24; GY; H.S.; -FUSE BLOCK-JUNCTION; BOX (J/B); 10; 123; 456; 78;
[Wiring diagram TCWT0442E, text continued: *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-171] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0378E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-NONDTC-03; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; BATTERY; FUSE BLOCK; 10A; (J/B); REFER TO PG-POWER.; 20; E101; 8C; R/Y; STOP; LAMP; DEPRESSED; SWITCH; E111; RELEASED; P/L; E108; 42G; M15; BRAKE SW; UNIFIED METER; AND A/C AMP.; M48; REFER TO THE FOLLOWING.; 10; -SUPER MULTIPLE; 11; 12; 13; 14; 15; 16; 17; 18; 19; H.S.; JUNCTION (SMJ); GY; -FUSE BLOCK-JUNCTION; BOX (J/B).]

# [AT-172] TROUBLE DIAGNOSIS FOR SYMPTOMS › Wiring Diagram — AT — NONDTC (continued) — 2007 350Z service manual, Automatic Transmission

TCM terminals and data are reference value. Measured between each terminal and ground.

| Terminal | Wire color | Item | Condition |  | Data (Approx.) |
|---|---|---|---|---|---|
| 3 | L | CAN-H | — |  | — |
| 4 | PU/W | K-line (CONSULT- III signal) | The terminal is connected to the data link connector for CONSULT-III. |  | — |
| 7 | Y | Back-up lamp relay |  | Selector lever in “R” position. | 0 V |
| 7 | Y | Back-up lamp relay |  | Selector lever in other positions. | Battery voltage |
| 8 | P | CAN-L | — |  | — |

# [AT-172] TROUBLE DIAGNOSIS FOR SYMPTOMS › A/T Check Indicator Lamp Does Not Come On › SYMPTOM: — 2007 350Z service manual, Automatic Transmission

**A/T CHECK indicator lamp does not come on for about 2 seconds when turning ignition switch to ON.**
**DIAGNOSTIC PROCEDURE**

# [AT-172] TROUBLE DIAGNOSIS FOR SYMPTOMS › A/T Check Indicator Lamp Does Not Come On › DIAGNOSTIC PROCEDURE › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-172] TROUBLE DIAGNOSIS FOR SYMPTOMS › A/T Check Indicator Lamp Does Not Come On › DIAGNOSTIC PROCEDURE › 2. CHECK A/T CHECK INDICATOR LAMP CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check combination meter. Refer to DI-4, "COMBINATION METERS" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace damaged parts.

# [AT-172] TROUBLE DIAGNOSIS FOR SYMPTOMS › A/T Check Indicator Lamp Does Not Come On › DIAGNOSTIC PROCEDURE › 3. CHECK TCM POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

Check TCM power supply and ground circuit. Refer to AT-162, "MAIN POWER SUPPLY AND GROUND CIR- CUIT" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> Repair or replace damaged parts.

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › Engine Cannot Be Started in “P” or “N” Position › SYMPTOM: — 2007 350Z service manual, Automatic Transmission

• Engine cannot be started with selector lever in “P” or “N” position.
• Engine can be started with selector lever in “D” or “R” position.
**DIAGNOSTIC PROCEDURE**

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › Engine Cannot Be Started in “P” or “N” Position › DIAGNOSTIC PROCEDURE › 1. CHECK PNP SWITCH CIRCUIT — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Do the self-diagnostic results indicate PNP switch?
  YES    >> Check the malfunctioning system. Refer to AT-102, "DTC P0705 PARK/NEUTRAL POSITION
          SWITCH" .
  NO    >> GO TO 2.

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › Engine Cannot Be Started in “P” or “N” Position › DIAGNOSTIC PROCEDURE › 2. CHECK A/T POSITION — 2007 350Z service manual, Automatic Transmission

Check A/T position. Refer to AT-206, "Checking of A/T Position" . OK or NG
  OK    >> GO TO 3.
  NG    >> Adjust A/T position. Refer to AT-206, "Adjustment of A/T Position" .

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › Engine Cannot Be Started in “P” or “N” Position › DIAGNOSTIC PROCEDURE › 3. CHECK STARTING SYSTEM — 2007 350Z service manual, Automatic Transmission

Check starting system. Refer to SC-8, "STARTING SYSTEM" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> Repair or replace damaged parts.

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “P” Position, Vehicle Moves When Pushed › SYMPTOM: — 2007 350Z service manual, Automatic Transmission

**Even though the selector lever is set in the “P” position, the parking mechanism is not actuated, allowing the vehicle to be moved when it is pushed.**
**DIAGNOSTIC PROCEDURE**

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “P” Position, Vehicle Moves When Pushed › DIAGNOSTIC PROCEDURE › 1. CHECK A/T POSITION — 2007 350Z service manual, Automatic Transmission

Check A/T position. Refer to AT-206, "Checking of A/T Position" . OK or NG
  OK    >> GO TO 2.
  NG    >> Adjust A/T position. Refer to AT-206, "Adjustment of A/T Position" .

# [AT-173] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “P” Position, Vehicle Moves When Pushed › DIAGNOSTIC PROCEDURE › 2. CHECK PARKING COMPONENTS — 2007 350Z service manual, Automatic Transmission

Check parking components. Refer to AT-227, "Parking Components" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> Repair or replace damaged parts.

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › SYMPTOM: — 2007 350Z service manual, Automatic Transmission

**Vehicle moves forward or backward when selecting “N” position.**
**DIAGNOSTIC PROCEDURE**

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 1. CHECK PNP SWITCH CIRCUIT — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Do the self-diagnostic results indicate PNP switch?
  YES    >> Check the malfunctioning system. Refer to AT-102, "DTC P0705 PARK/NEUTRAL POSITION
          SWITCH" .
  NO    >> GO TO 2.

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 2. CHECK A/T POSITION — 2007 350Z service manual, Automatic Transmission

Check A/T position. Refer to AT-206, "Checking of A/T Position" . OK or NG
  OK    >> GO TO 3.
  NG    >> Adjust A/T position. Refer to AT-206, "Adjustment of A/T Position" .

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 3. CHECK A/T FLUID LEVEL — 2007 350Z service manual, Automatic Transmission

Check A/T fluid level. Refer to AT-12, "Checking A/T Fluid" . OK or NG
  OK    >> GO TO 4.
  NG    >> Refill ATF.

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 4. CHECK A/T FLUID CONDITION — 2007 350Z service manual, Automatic Transmission

1. Remove oil pan. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Check A/T fluid condition. Refer to AT-49, "A/T Fluid Condition Check" .
OK or NG
  OK    >> GO TO 5.
  NG    >> Check the malfunction items. If any items are damaged, repair or replace damaged parts. Refer to
          AT-59, "Symptom Chart"  (Symptom No. 67).

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 5. CHECK SYMPTOM — 2007 350Z service manual, Automatic Transmission

Check again. Refer to AT-53, "Check at Idle" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 6.

# [AT-174] TROUBLE DIAGNOSIS FOR SYMPTOMS › In “N” Position, Vehicle Moves › DIAGNOSTIC PROCEDURE › 6. CHECK TCM — 2007 350Z service manual, Automatic Transmission

1. Check TCM input/output signals. Refer to AT-83, "TCM Input/Output Signal Reference Values" .
2. If NG, recheck A/T assembly harness connector terminals for damage or loose connection with harness connector.
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Repair or replace damaged parts.

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › SYMPTOM: — 2007 350Z service manual, Automatic Transmission

**A noticeable shock occurs when the selector lever is shifted from the “N” to “D” position.**
**DIAGNOSTIC PROCEDURE**

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 1. CHECK SELF-DIAGNOSTIC RESULTS — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "Diagnostic Procedure Without CONSULT-III" . Is any malfunction detected by self-diagnostic results?
  YES    >> Check the malfunctioning system. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-93,
          "Judgment Self-diagnosis Code" .
  NO    >> GO TO 2.

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 2. ENGINE IDLE SPEED — 2007 350Z service manual, Automatic Transmission

Check engine idle speed. Refer to EC-76, "Idle Speed and Ignition Timing Check" . OK or NG
  OK    >> GO TO 3.
  NG    >> Adjust engine idle speed. Refer to EC-76, "Idle Speed and Ignition Timing Check" .

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 3. CHECK A/T POSITION — 2007 350Z service manual, Automatic Transmission

Check A/T position. Refer to AT-206, "Checking of A/T Position" . OK or NG
  OK    >> GO TO 4.
  NG    >> Adjust A/T position. Refer to AT-206, "Adjustment of A/T Position" .

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 4. CHECK A/T FLUID LEVEL — 2007 350Z service manual, Automatic Transmission

Check A/T fluid level. Refer to AT-12, "Checking A/T Fluid" . OK or NG
  OK    >> GO TO 5.
  NG    >> Refill ATF.

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 5. CHECK LINE PRESSURE — 2007 350Z service manual, Automatic Transmission

Check line pressure at idle with selector lever in “D” position. Refer to AT-50, "LINE PRESSURE TEST" . OK or NG
  OK    >> GO TO 8.
  NG - 1 >> Line pressure high: GO TO 6. NG - 2 >> Line pressure low: GO TO 7.

Everyday words: automatic gearbox only: transmission line pressure test, not for the engine.

# [AT-175] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 6. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

1. Check control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disassemble A/T. Refer to AT-255, "DISASSEMBLY" .
3. Check the following.
– Oil pump assembly. Refer to AT-271, "Oil Pump" .
OK or NG
  OK    >> GO TO 8.
  NG    >> Repair or replace damaged parts.

# [AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 7. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

1. Check control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disassemble A/T. Refer to AT-255, "DISASSEMBLY" .
3. Check the following.
– Oil pump assembly. Refer to AT-271, "Oil Pump" .
– Power train system. Refer to AT-255, "DISASSEMBLY" .
– Transmission case. Refer to AT-255, "DISASSEMBLY" .
OK or NG
  OK    >> GO TO 8.
  NG    >> Repair or replace damaged parts.

# [AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 8. CHECK A/T FLUID CONDITION — 2007 350Z service manual, Automatic Transmission

1. Remove oil pan. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Check A/T fluid condition. Refer to AT-49, "A/T Fluid Condition Check" .
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 9.

# [AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 9. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check the malfunction items. If any items are damaged, repair or replace damaged parts. Refer to AT-59, "Symptom Chart"  (Symptom No. 1). OK or NG
  OK    >> GO TO 10.
  NG    >> Repair or replace damaged parts.

# [AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 10. CHECK SYMPTOM — 2007 350Z service manual, Automatic Transmission

Check again. Refer to AT-53, "Check at Idle" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 11.

# [AT-176] TROUBLE DIAGNOSIS FOR SYMPTOMS › Large Shock (“N” to “D” Position) › DIAGNOSTIC PROCEDURE › 11. CHECK TCM — 2007 350Z service manual, Automatic Transmission

1. Check TCM input/output signals. Refer to AT-83, "TCM Input/Output Signal Reference Values" .
2. If NG, recheck A/T assembly harness connector terminals for damage or loose connection with harness connector.
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Repair or replace damaged parts.
