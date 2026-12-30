# [AT-168] A/T INDICATOR CIRCUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-168 (AT.pdf page 168), parts group 24810, Revision: 2006 November.

In this file: Description (AT-168); CONSULT-III Reference Value (AT-168); Diagnostic Procedure (AT-168).

# [AT-168] A/T INDICATOR CIRCUIT › Description — 2007 350Z service manual, Automatic Transmission

The TCM sends the switch signals to unified meter and A/C amp. By CAN communication line. Then manual mode switch position is indicated on the A/T position indicator.

# [AT-168] A/T INDICATOR CIRCUIT › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| GEAR | During driving | 1, 2, 3, 4, 5 |

# [AT-168] A/T INDICATOR CIRCUIT › Diagnostic Procedure › 1. CHECK INPUT SIGNALS — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Start engine.
2. Select “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and read out the value of “GEAR”.
3. Drive vehicle in the manual mode, and confirm that the actual gear position and the meter's indication of the position mutually coincide when the selector lever is shifted to the “+ (up)” or “- (down)” side (1st ⇔ 5th gear).
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Check the following.

# [AT-168] A/T INDICATOR CIRCUIT › Diagnostic Procedure › A/T INDICATOR SYMPTOM CHART — 2007 350Z service manual, Automatic Transmission

| Items | Presumed Location of Trouble |
|---|---|
| The actual gear position does not change, or shifting into the manual mode is not possible (no gear shifting in the manual mode possible). The A/T position indicator is not indicated. | Manual mode switch Refer to AT-157, "DTC P1815 MANUAL MODE SWITCH" . A/T main system (Fail-safe function actuated) • Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" . |
| The actual gear position changes, but the A/T position indicator is not indicated. | Perform the self-diagnosis function. • Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" . |
| The actual gear position and the indication on the A/T position indicator do not coincide. | Perform the self-diagnosis function. • Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" . |

# [AT-168] A/T INDICATOR CIRCUIT › Diagnostic Procedure › A/T INDICATOR SYMPTOM CHART (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items | Presumed Location of Trouble |
|---|---|
| Only a specific position or positions is/are not indicated on the A/T position indicator. | Check the unified meter and A/C amp. • Refer to DI-4, "COMBINATION METERS" . |
