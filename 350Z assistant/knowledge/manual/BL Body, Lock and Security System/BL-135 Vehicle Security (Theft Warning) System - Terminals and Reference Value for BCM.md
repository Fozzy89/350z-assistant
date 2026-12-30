# [BL-135 to BL-145] VEHICLE SECURITY (THEFT WARNING) SYSTEM — Terminals and Reference Value for BCM — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-135 to BL-145 (BL.pdf pages 135–145), parts group 28491, Revision: 2006 November. Part 2 of 3 of the topic “VEHICLE SECURITY (THEFT WARNING) SYSTEM”.

In this file: Terminals and Reference Value for BCM (BL-135); Terminals and Reference Value for IPDM E/R (BL-137); CONSULT-III Function (BCM) (BL-137); CONSULT-III Function (IPDM E/R) (BL-138); Trouble Diagnosis (BL-138); Preliminary Check (BL-139); Symptom Chart (BL-140); Diagnostic Procedure 1 (BL-141).

# [BL-135] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Terminals and Reference Value for BCM — 2007 350Z service manual, Body, Lock and Security System

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 11 | LG | Ignition switch (ACC) | Input | Ignition switch (ACC or ON) | Battery voltage |
| 12 | P | Passenger side door switch | Input | ON (Open) → OFF (Closed) | 0 → 5 |
| 18 | B | Remote keyless entry receiver (Ground) | — | — | 0 |
| 19 | Y | Remote keyless entry receiver (Power supply) | Output | Key is inserted is IGN key cylinder | 0 |
| 19 | Y | Remote keyless entry receiver (Power supply) | Output | All door closed | [Figure OCC3881D] |
| 20 | L | Remote keyless entry receiver (Signal) | Input | Key is inserted is IGN key cylinder | 0 |
| 20 | L | Remote keyless entry receiver (Signal) | Input | Stand-by | [Figure OCC3879D] |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-135] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 20 | L | Remote keyless entry receiver (Signal) | Input | When remote keyless entry receiver receives signal from keyfob | [Figure OCC3880D] |
| 22 | Y | Power window switch (Serial link) | Input/ Output | Driver side door and passenger side door are closed. (Each door switch is OFF) | [Figure PIIA2344J] |
| 23 | G/OR | Security indicator lamp | Output | Goes off → Illuminates (Every 2.4 seconds) | Battery voltage → 0 |
| 39 | L | CAN-H | Input/ Output | — | — |
| 40 | P | CAN-L | Input/ Output | — | — |
| 42 | GY | Ignition switch (ON) | Input | Ignition switch (ON or START) | Battery voltage |
| 52 | B | Ground | — | — | 0 |

# [BL-135] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 55 | R | Power source (Fusible link) | Input | — | Battery voltage |
| 57 | R | Trunk room lamp switch (For Roadster) | Input | ON (Open) → OFF (Closed) | 0 → Battery voltage*¹ |
| 58 | R/W | Back door switch (For Coupe) | Input | ON (Open) → OFF (Closed) | 0 → Battery voltage*¹ |

[Figure OCC3881D. Text in the figure: 0.2s.]
[Figure OCC3879D. Text in the figure: 0.2s.]
[Figure OCC3880D. Text in the figure: (V); 6420; 0.2s.]
[Figure PIIA2344J. Text in the figure: (V); 200 ms.]
    62    L    Driver side door switch    Input ON (Open) → OFF (Closed)    0 → 5

# [BL-136] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

*1: When interior lamp battery saver control is in OFF: Approx.5V.

# [BL-137] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Terminals and Reference Value for IPDM E/R — 2007 350Z service manual, Body, Lock and Security System

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage [V] (Approx.) |
|---|---|---|---|---|---|
| 38 | B | Ground | — | — | 0 |
| 48 | L | CAN-H | Input/ Output | — | — |
| 49 | P | CAN-L | Input/ Output | — | — |
| 51 | G/B | Horn relay | Output | ON → OFF | 0 → Battery voltage |
| 60 | B | Ground | — | — | 0 |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-137] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (BCM) › CONSULT-III APPLICATION ITEM › Work Support — 2007 350Z service manual, Body, Lock and Security System

| Test Item | Description |
|---|---|
| SECURITY ALARM SET | This mode is able to confirm and change security alarm ON-OFF setting. |
| THEFT ALM TRG | The switch which triggered vehicle security alarm is recorded. This mode is able to confirm and erase the record of vehicle security alarm. The trigger data can be erased by touching “CLEAR” on CONSULT-III screen. |

**Data Monitor**

| Monitored Item | Description |
|---|---|
| IGN ON SW | Indicates [ON/OFF] condition of ignition switch. |
| ACC ON SW | Indicates [ON/OFF] condition of ignition switch in ACC position. |
| KEY CYL LK SW | Indicates [ON/OFF] condition of lock signal from key cylinder switch. |
| KEY CYL UN SW | Indicates [ON/OFF] condition of unlock signal from key cylinder switch. |
| DOOR SW-DR | Indicates [ON/OFF] condition of driver side door switch. |
| DOOR SW-AS | Indicates [ON/OFF] condition of passenger side door switch. |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-137] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (BCM) › CONSULT-III APPLICATION ITEM › Data Monitor (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Monitored Item | Description |
|---|---|
| BACK DOOR SW | Indicates [ON/OFF] condition of back door switch. |
| TRUNK OPNR SW | Indicates [ON/OFF] condition of trunk room lamp switch. (Roadster models) |
| TRUNK OPN MNTR | This is displayed even when it is not equipped. Indicates [ON/OFF] condition of trunk lid opener switch. (Roadster models) |
| TRUNK KEY SW | This is displayed even when it is not equipped. |
| DOOR SW-RR | This is displayed even when it is not equipped. |
| HOOD SW | Indicates [ON/OFF] condition of hood switch. |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-137] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (BCM) › CONSULT-III APPLICATION ITEM › Data Monitor (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Monitored Item | Description |
|---|---|
| LOCK SW DR/AS | Indicates [ON/OFF] condition of lock signal from driver and passenger side door lock/unlock switch. |
| UNLK SW DR/AS | Indicates [ON/OFF] condition of unlock signal from driver and passenger side door lock/unlock switch. |
| LK BUTTON/SIG | Indicates [ON/OFF] condition of lock signal from key fob. |
| UN BUTTON/SIG | Indicates [ON/OFF] condition of unlock signal from key fob. |

# [BL-137] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (BCM) › CONSULT-III APPLICATION ITEM › Data Monitor (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Monitored Item | Description |
|---|---|
| TRUNK BTN/SIG | Indicate [ON/OFF] condition of back door open signal from key fob (for Coupe). Indicates [ON/OFF] condition of trunk open signal from key fob (for Roadster). |

**Active Test**

| Test Item | Description |
|---|---|
| THEFT IND | This test is able to check security indicator lamp operation. The lamp will be turned on when “ON” on CONSULT-III screen is touched. |

# [BL-138] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (BCM) › CONSULT-III APPLICATION ITEM › Active Test (continued) — 2007 350Z service manual, Body, Lock and Security System

| Test Item | Description |
|---|---|
| HORN | This test is able to check vehicle security horn (horn alarm) operation. The horns will be activated for 0.5 seconds after “ON” on CONSULT-III screen is touched. |
| HEAD LAMP | This test is able to check vehicle security lamp (headlamp alarm) operation. The headlamps will be activated for 0.5 seconds after “ON” on CONSULT-III screen is touched. |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-138] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CONSULT-III Function (IPDM E/R) › CONSULT-III APPLICATION ITEM › Data Monitor — 2007 350Z service manual, Body, Lock and Security System

| Monitored Item | Description |
|---|---|
| HL LO REQ | Indicates [ON/OFF] condition of headlamp low beam. |
| HL HI REQ | Indicates [ON/OFF] condition of headlamp high beam. |
| HOOD SW | Indicates [ON/OFF] condition of hood switch. |
| THFT HRN REQ | Indicates [ON/OFF] condition of horn relay. |

**Active Test**

| Test Item | Description |
|---|---|
| LAMPS | This test is able to check theft warning lamp (headlamp alarm) operation. The headlamps will be activated for 0.5 seconds after “ON” on CONSULT-III screen is touched. |
| HORN | This test is able to check theft warning horn (horn alarm) operation. The horns will be activated for 0.5 seconds after “ON” on CONSULT-III screen is touched. |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-138] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Trouble Diagnosis › WORK FLOW — 2007 350Z service manual, Body, Lock and Security System

[Figure LIIA0123E. Text in the figure: CHECK IN; LISTEN TO CUSTOMER COMPLAINT; Do "POWER DOOR LOCK SYSTEM" and "REMOTE KEYLESS ENTRY SYSTEM " work properly?; NO; YES; Perform diagnosis and repair.; Perform diagnostic procedure; according to the symptom chart.; Check again if "POWER DOOR LOCK SYSTEM"; Eliminate the cause of malfunction; NG; and "REMOTE KEYLESS ENTRY SYSTEM".; referring to symptom chart.; OK; FINAL CHECK Confirm that the malfunction is completely fixed by operating the system.; CHECK.]
• “POWER DOOR LOCK SYSTEM” Diagnosis; refer to BL-35, "Work Flow" .

Everyday words: car alarm, alarm goes off, theft light.

# [BL-139] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Trouble Diagnosis › WORK FLOW (continued) — 2007 350Z service manual, Body, Lock and Security System

• “REMOTE KEYLESS ENTRY” Diagnosis; refer to BL-75, "Work Flow" .

# [BL-139] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Preliminary Check — 2007 350Z service manual, Body, Lock and Security System

The system operation is canceled by turning ignition switch to “ACC” at any step between START and ARMED in the following flow chart.
[Figure PIIA8954E. Text in the figure: START; Note : Before starting operation check,open front windows.; DISARMED; Turn ignition switch "OFF" and pull out key from key cylinder.; Close all doors and hood.; PRE-ARMED; Lock doors using key or keyfob.; "SECURITY" indicatior lamp should illuminate for 30 seconds.; NG; SYMPTOM1; Hazard lamps should illuminate when door is locked using keyfob.; OK; ARMED; Security indicator lamp will start blink.; ALARM; Unlock any door without key or keyfob.; or open hood, back door or trunk without key.; The vehicle security system should be in alarm phase.; SYMPTOM 2; Alarm (horn and headlamp) will operate.; SYMPTOM 3; Unlock any door or open back door or trunk using key or keyfob.; Alarm (horn and headlamp) should stop.; SYMPTOM 4; Hazard lamps should illuminate; when door is unlocked using keyfob.; System is OK..]

Everyday words: car alarm, alarm goes off, theft light.

# [BL-139] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Preliminary Check (continued) — 2007 350Z service manual, Body, Lock and Security System

After performing preliminary check, go to symptom chart. Refer to BL-140, "Symptom Chart" .

# [BL-140] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Symptom Chart — 2007 350Z service manual, Body, Lock and Security System

| PROCEDURE |  |  | Diagnostic procedure | Reference page |
|---|---|---|---|---|
| SYMPTOM |  |  | Diagnostic procedure | Reference page |
| 1 | Vehicle security system cannot be set by ···· | Door switch | Diagnostic Procedure 1 (Check door, hood, back door switch or trunk room lamp switch) | BL-141 |
| 1 | Vehicle security system cannot be set by ···· | Lock/unlock switch | Diagnostic Procedure 6 (Check door lock/unlock switch) | BL-149 |
| 1 | Vehicle security system cannot be set by ···· | Door outside key | Diagnostic Procedure 3 (Check door key cylinder switch) | BL-147 |
| 1 | Vehicle security system cannot be set by ···· | Key fob | Check remote keyless entry system function. | BL-61 |
| 1 | Vehicle security system cannot be set by ···· | BCM | If the above systems are “OK”, replace BCM. | BCS-17 |

Everyday words: car alarm, alarm goes off, theft light.

# [BL-140] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Symptom Chart (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| PROCEDURE |  |  | Diagnostic procedure | Reference page |
|---|---|---|---|---|
| 1 | Security indicator does not turn “ON”. |  | Diagnostic Procedure 2 (Check security indicator lamp) | BL-146 |
| 1 | Security indicator does not turn “ON”. |  | If the above systems are “OK”, replace BCM. | BCS-17 |
| 2 | *1 Vehicle security system does not alarm when ···· | Any door is opened. | Diagnostic Procedure 1 (Check door, hood and trunk room lamp switch) | BL-141 |
| 2 | *1 Vehicle security system does not alarm when ···· | Any door is opened. | If the above systems are “OK”, replace BCM. | BCS-17 |
| 3 | Vehicle security alarm does not activate. | Horn alarm | Diagnostic Procedure 4 (Check vehicle security horn alarm) | BL-148 |
| 3 | Vehicle security alarm does not activate. | Horn alarm | If the above systems are “OK”, replace BCM. | BCS-17 |

# [BL-140] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Symptom Chart (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| PROCEDURE |  |  | Diagnostic procedure | Reference page |
|---|---|---|---|---|
| 3 | Vehicle security alarm does not activate. | Headlamp alarm | Diagnostic Procedure 5 (Check vehicle security headlamp alarm) | BL-148 |
| 3 | Vehicle security alarm does not activate. | Headlamp alarm | If the above systems are “OK”, replace BCM. | BCS-17 |
| 4 | Vehicle security system cannot be canceled by ···· | Door outside key | Diagnostic Procedure 3 (Check door key cylinder switch) | BL-147 |
| 4 | Vehicle security system cannot be canceled by ···· | Key fob | Check remote keyless entry system function. | BL-61 |
| 4 | Vehicle security system cannot be canceled by ···· | Key fob | If the above systems are “OK”, replace BCM. | BCS-17 |

*1: Make sure the system is in the armed phase.

# [BL-141] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 1 CHECK DOOR SWITCH › Check driver side door switch and passenger side door switch › 1. CHECK DOOR SWITCH INPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

**With CONSULT-III**
Check door switches (“DOOR SW-DR” and “DOOR SW-AS”) in “DATA MONITOR” mode with CONSULT-III.

| Monitor item | Condition |
|---|---|
| DOOR SW-DR | OPEN : ON |
| DOOR SW-DR | CLOSE : OFF |
| DOOR SW-AS | OPEN : ON |
| DOOR SW-AS | CLOSE : OFF |

    **Without CONSULT-III**
Check voltage between BCM connector and ground.
[Figure PIIA9539E. Text in the figure: CONNECT; H.S.; BCM connector.]

Everyday words: car alarm, alarm goes off, theft light.

# [BL-141] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 1 CHECK DOOR SWITCH › Check driver side door switch and passenger side door switch › 1. CHECK DOOR SWITCH INPUT SIGNAL (continued) — 2007 350Z service manual, Body, Lock and Security System

| Item | Connector | Terminal (Wire color) |  | Condition of door switch | Voltage [V] (Approx.) |
|---|---|---|---|---|---|
| Item | Connector | (+) | (–) | Condition of door switch | Voltage [V] (Approx.) |
| Driver side door switch | B83 | 62 (L) | Ground | Open | 0 |
| Driver side door switch | B83 | 62 (L) | Ground | Close | 5 |
| Passenger side door switch | M90 | 12 (P) | Ground | Open | 0 |
| Passenger side door switch | M90 | 12 (P) | Ground | Close | 5 |

OK or NG
  OK    >> Door switch is OK, and go to the following
          • BL-143, "1 – 2 CHECK BACK DOOR SWITCH (COUPE)"
          • BL-145, "1 – 3 CHECK TRUNK LID LOCK ASSEM- BLY (TRUNK ROOM LAMP SWITCH) (ROADSTER)"
  NG    >> GO TO 2.

# [BL-142] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 1 CHECK DOOR SWITCH › Check driver side door switch and passenger side door switch › 2. CHECK DOOR SWITCH CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Disconnect door switch and BCM connector.
3. Check continuity between door switch harness connector B17, B23 terminal 1 and BCM harness connector B83 terminal 62 (driver side) or M90 terminal 12 (passenger side).
        **Driver side door**
[Figure PIIA9540E. Text in the figure: DISCONNECT; H.S.; Door switch; connector; BCM connector.]
        **1 (L) - 62 (L)    : Continuity should exist.**
        **Passenger side door**
        **1 (P) - 12 (P)    : Continuity should exist.**
4. Check continuity between door switch harness connector B17, B23 terminal 1 and ground.
        **Each door switch**
        **1 (W or P) - Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace door switch harness.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-142] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 1 CHECK DOOR SWITCH › Check driver side door switch and passenger side door switch › 3. CHECK DOOR SWITCH — 2007 350Z service manual, Body, Lock and Security System

Check continuity between door switch B17 (driver side) or B23 (passenger side) terminal 1 and ground part of door switch.
[Figure PIIA3351E. Text in the figure: DISCONNECT; T.S.; Door switch.]

| Terminal |  | Condition of door switch | Continuity |
|---|---|---|---|
| 1 | Ground part of door switch | Pushed | No |
| 1 | Ground part of door switch | Released | Yes |

OK or NG
  OK    >> GO TO 4.
  NG    >> Replace door switch.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-143] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 1 CHECK DOOR SWITCH › Check driver side door switch and passenger side door switch › 4. CHECK DOOR SWITCH INPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

1. Connect BCM connector.
2. Check voltage between BCM harness connectors B83 (driver side), M90 (passenger side) terminals 62, 12 and ground.
[Figure PIIA9539E. Text in the figure: CONNECT; H.S.; BCM connector.]
        **62 (L) – Ground    : Approx. 5V**
        **12 (P) – Ground    : Approx. 5V**
OK or NG
  OK    >> Check harness connection.
  NG    >> Replace BCM.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-143] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 2 CHECK BACK DOOR SWITCH (COUPE) › 1. CHECK BACK DOOR SWITCH INPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

**With CONSULT-III**
Check back door switch (“BACK DOOR SW”) in “DATA MONITOR” mode with CONSULT-III.

| Monitor item | Condition |
|---|---|
| BACK DOOR SW | OPEN : ON |
| BACK DOOR SW | CLOSE : OFF |

    **Without CONSULT-III**
Check voltage between BCM connector and ground.
[Figure PIIB3793E. Text in the figure: H.S.; BCM connector.]

| Connector | Terminal (Wire color) |  | Condition of back door switch | Voltage [V] (Approx.) |
|---|---|---|---|---|
| Connector | (+) | (–) | Condition of back door switch | Voltage [V] (Approx.) |
| M83 | 58 (R/W) | Ground | Open | 0 |
| M83 | 58 (R/W) | Ground | Close | Buttery voltage |

OK or NG
  OK    >> Back door switch is OK.
  NG    >> GO TO 2.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-144] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 2 CHECK BACK DOOR SWITCH (COUPE) › 2. CHECK BACK DOOR SWITCH CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Disconnect BCM and back door switch connectors.
3. Check continuity between BCM harness connector B83 terminal 58 and back door switch harness connector T12 terminal 1.
        **58 (R/W) - 1 (R/W)    : Continuity should exist.**
[Figure PIIB3794E. Text in the figure: H.S.; BCM connector; Back door; switch connector.]
4. Check continuity between BCM harness connector B83 terminal 58 and ground.
        **58 (R/W) - Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace back door switch harness.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-144] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 2 CHECK BACK DOOR SWITCH (COUPE) › 3. CHECK BACK DOOR SWITCH — 2007 350Z service manual, Body, Lock and Security System

Check continuity between door switch terminals 1 and 3.
[Figure PIIA4316E. Text in the figure: DISCONNECT; T.S.; Back door switch.]

| Terminal |  | Condition of back door switch | Continuity |
|---|---|---|---|
| 1 | 3 | Open position | Yes |
| 1 | 3 | Closed position | No |

OK or NG
  OK    >> GO TO 4.
  NG    >> Replace back door switch.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-144] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Diagnostic Procedure 1 › 1 – 2 CHECK BACK DOOR SWITCH (COUPE) › 4. CHECK BACK DOOR SWITCH GROUND CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

Check continuity between back door switch harness connector T12 terminal 3 and ground.
[Figure PIIA2490E. Text in the figure: DISCONNECT; H.S.; Back door; switch connector.]
        **3 (B) - Ground    : Continuity should exist.**
OK or NG
  OK    >> Back door switch circuit is OK.
  NG    >> Repair or replace harness.

Everyday words: car alarm, alarm goes off, theft light.

