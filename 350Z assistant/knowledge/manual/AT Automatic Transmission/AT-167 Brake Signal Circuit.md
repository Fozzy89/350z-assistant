# [AT-167] BRAKE SIGNAL CIRCUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-167 (AT.pdf page 167), parts group 25320, Revision: 2006 November.

In this file: CONSULT-III Reference Value (AT-167); Diagnostic Procedure (AT-167).

# [AT-167] BRAKE SIGNAL CIRCUIT › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| BRAKE SW | Depressed brake pedal. | ON |
| BRAKE SW | Released brake pedal. | OFF |

# [AT-167] BRAKE SIGNAL CIRCUIT › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "TCM SELF-DIAG- NOSTIC PROCEDURE (NO TOOLS)" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-167] BRAKE SIGNAL CIRCUIT › Diagnostic Procedure › 2. CHECK STOP LAMP SWITCH CIRCUIT — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Read out ON/OFF switching action of the “BRAKE SW”.

| Item name | Condition | Display value |
|---|---|---|
| BRAKE SW | Depressed brake pedal. | ON |
| BRAKE SW | Released brake pedal. | OFF |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 3.

# [AT-167] BRAKE SIGNAL CIRCUIT › Diagnostic Procedure › 3. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Automatic Transmission

Check continuity between stop lamp switch harness connector E111 terminals 3 and 4. Refer to AT-169, "Wiring Diagram — AT — NON- DTC" .
[Figure SCIA2126E. Text in the figure: DISCONNECT; T.S.; Stop lamp switch; harness connector.]

| Condition | Continuity |
|---|---|
| When brake pedal is depressed | Yes |
| When brake pedal is released | No |

**Check stop lamp switch after adjusting brake pedal — refer to BR-7, "BRAKE PEDAL" .**
OK or NG
  OK    >> Check the following. If NG, repair or replace damaged
          parts.
          • Harness for short or open between battery and stop lamp switch.
          • Harness for short or open between stop lamp switch and unified meter and A/C amp.
          • 10 A fuse (No. 20, located in fuse block).
  NG    >> Repair or replace the stop lamp switch.
