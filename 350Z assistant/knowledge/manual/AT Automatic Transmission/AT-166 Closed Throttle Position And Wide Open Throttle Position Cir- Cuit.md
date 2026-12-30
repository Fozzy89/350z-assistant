# [AT-166] CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- CUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-166 (AT.pdf page 166), Revision: 2006 November.

In this file: CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- (AT-166); CONSULT-III Reference Value (AT-166); Diagnostic Procedure (AT-166).

# [AT-166] CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- CUIT › CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- — 2007 350Z service manual, Automatic Transmission

CUIT    PFP:18002

# [AT-166] CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- CUIT › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| CLSD THL POS | Released accelerator pedal. | ON |
| CLSD THL POS | Fully depressed accelerator pedal. | OFF |
| W/O THL POS | Fully depressed accelerator pedal. | ON |
| W/O THL POS | Released accelerator pedal. | OFF |

# [AT-166] CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- CUIT › Diagnostic Procedure › 1. CHECK CAN COMMUNICATION LINE — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" , AT-92, "TCM SELF-DIAG- NOSTIC PROCEDURE (NO TOOLS)" . Is a malfunction in the CAN communication indicated in the results?
  YES    >> Check CAN communication line. Refer to AT-94, "DTC U1000 CAN COMMUNICATION LINE" .
  NO    >> GO TO 2.

# [AT-166] CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIR- CUIT › Diagnostic Procedure › 2. CHECK THROTTLE POSITION SIGNAL CIRCUIT — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Depress accelerator pedal and read out the value of “CLSD THL POS” and “W/O THL POS”.

| Accelerator Pedal Operation | Monitor Item |  |
|---|---|---|
| Accelerator Pedal Operation | CLSD THL POS | W/O THL POS |
| Released | ON | OFF |
| Fully depressed | OFF | ON |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> Check the following. If NG, repair or replace damaged parts.
          • Perform self-diagnosis for “ENGINE” with CONSULT-III. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
          • Open circuit or short to ground or short to power in harness or connectors.
          • Pin terminals for damage or loose connection with harness connector.
