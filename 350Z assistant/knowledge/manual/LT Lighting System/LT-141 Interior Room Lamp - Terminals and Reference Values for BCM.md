# [LT-141 to LT-146] INTERIOR ROOM LAMP — Terminals and Reference Values for BCM — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-141 to LT-146 (LT.pdf pages 141–146), parts group 26410, Revision: 2006 November. Part 2 of 4 of the topic “INTERIOR ROOM LAMP”.

In this file: Terminals and Reference Values for BCM (LT-141); How to Proceed with Trouble Diagnosis (LT-141); Preliminary Check (LT-142); CONSULT-III Function (BCM) (LT-143); Map Lamp Control Does Not Operate (Coupe models) (LT-144).

# [LT-141] INTERIOR ROOM LAMP › Terminals and Reference Values for BCM — 2007 350Z service manual, Lighting System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  |  | Reference value |
|---|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Operation or condition | Reference value |
| 1 | PU | Ignition keyhole illumination signal | OFF | Door is locked. (SW OFF) |  |  | Battery voltage |
| 1 | PU | Ignition keyhole illumination signal | OFF | Door is unlocked. (SW ON) |  |  | Approx. 0 V |
| 12 | P | Front door switch AS signal | OFF | Front door switch AS | ON (open) |  | Approx. 0 V |
| 12 | P | Front door switch AS signal | OFF | Front door switch AS | OFF (closed) |  | Battery voltage |
| 22 | Y | Power window switch serial link | ON | — |  |  | [Figure PKIA7023E] |

Everyday words: dome light, map light stays on.

# [LT-141] INTERIOR ROOM LAMP › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  |  | Reference value |
|---|---|---|---|---|---|---|---|
| 37 | B/R | Key-in detection switch signal | OFF | Vehicle key is removed. |  |  | Approx. 0 V |
| 37 | B/R | Key-in detection switch signal | OFF | Vehicle key is inserted. |  |  | Battery voltage |
| 38 | W/L | Ignition power supply | ON | — |  |  | Battery voltage |
| 39 | L | CAN − H | — | — |  |  | — |
| 40 | P | CAN − L | — | — |  |  | — |
| 41 | R/B | Battery saver output signal | OFF | 30 minutes after ignition switch is turned to OFF. | 30 minutes after ignition switch is turned to OFF. | 30 minutes after ignition switch is turned to OFF. | Approx. 0 V |
| 41 | R/B | Battery saver output signal | ON | — |  |  | Battery voltage |

# [LT-141] INTERIOR ROOM LAMP › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  |  | Reference value |
|---|---|---|---|---|---|---|---|
| 42 | GY | Battery power supply | OFF | — |  |  | Battery voltage |
| 48 | P | Map lamp output signal | OFF | Map lamp door switch: DOOR position | Any door switch | ON (open) | Approx. 0 V |
| 48 | P | Map lamp output signal | OFF | Map lamp door switch: DOOR position | Any door switch | OFF (closed) | Battery voltage |
| 52 | B | Ground | ON | — |  |  | Approx. 0 V |
| 55 | R | Battery power supply | OFF | — |  |  | Battery voltage |
| 57*¹ | R/W | Trunk room lamp switch signal | OFF | Trunk room lamp switch | ON (open) |  | Approx. 0 V |
| 57*¹ | R/W | Trunk room lamp switch signal | OFF | Trunk room lamp switch | OFF (closed) |  | Battery voltage |

# [LT-141] INTERIOR ROOM LAMP › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  |  | Reference value |
|---|---|---|---|---|---|---|---|
| 58*² | R/W | Back door switch signal | OFF | Luggage room lamp switch | ON (open) |  | Approx. 0 V |
| 58*² | R/W | Back door switch signal | OFF | Luggage room lamp switch | OFF (closed) |  | Battery voltage |
| 62 | L | Front door switch DR signal | OFF | Front door switch DR | ON (open) |  | Approx. 0 V |
| 62 | L | Front door switch DR signal | OFF | Front door switch DR | OFF (closed) |  | Battery voltage |
| 64 | GY/R*¹ BR*² | Trunk room lamp*¹ or luggage lamp*² switch signal | OFF | Trunk room lamp*¹ or back door*² switch | ON (open) |  | Approx. 0 V |

# [LT-141] INTERIOR ROOM LAMP › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  |  | Reference value |
|---|---|---|---|---|---|---|---|
| 64 | GY/R*¹ BR*² | Trunk room lamp*¹ or luggage lamp*² switch signal | OFF | Trunk room lamp*¹ or back door*² switch | OFF (closed) |  | Battery voltage |

[Figure PKIA7023E. Text in the figure: (V); 20ms.]
*1: Roadster models, *2: Coupe models

# [LT-141] INTERIOR ROOM LAMP › How to Proceed with Trouble Diagnosis — 2007 350Z service manual, Lighting System

1. Confirm the symptom or customer complaint.
2. Understand operation description and function description. Refer to LT-128, "System Description" .
3. Perform preliminary check. Refer to LT-142, "Preliminary Check" .
4. Check symptom and repair or replace the cause of malfunction.
5. Does interior room lamp operate normally? If YES, GO TO 6. If NO, GO TO 4.
6. INSPECTION END

Everyday words: dome light, map light stays on.

# [LT-142] INTERIOR ROOM LAMP › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK — 2007 350Z service manual, Lighting System

Check for blown fuses and fusible link.

| Unit | Power source | Fuse and fusible link No. |
|---|---|---|
| BCM | Battery | F |
| BCM | Battery | 18 |
| BCM | Battery | 21 |
| BCM | Ignition switch ON or START position | 1 |

Refer to LT-133, "Wiring Diagram — ROOM/L —" . OK or NG
  OK    >> GO TO 2.
  NG    >> If fuse is blown, be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-
          4, "POWER SUPPLY ROUTING CIRCUIT" .

Everyday words: dome light, map light stays on.

# [LT-142] INTERIOR ROOM LAMP › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIB5199E. Text in the figure: COFF; ON; H.S.; BCM connector.]
2. Disconnect BCM connector.
3. Check voltage between BCM connector and ground.

| Terminals |  |  | Ignition switch position |  |
|---|---|---|---|---|
| (+) |  | (-) | OFF | ON |
| BCM connector | Terminal | (-) | OFF | ON |
| M90 | 38 | Ground | Approx. 0 V | Battery voltage |
| M91 | 42 | Ground | Battery voltage | Battery voltage |
| M91 | 55 | Ground | Battery voltage | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

Everyday words: dome light, map light stays on.

# [LT-142] INTERIOR ROOM LAMP › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Lighting System

Check continuity between BCM and ground.
[Figure PKIB5198E. Text in the figure: H.S.; BCM connector.]

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M91 | 52 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: dome light, map light stays on.

# [LT-143] INTERIOR ROOM LAMP › CONSULT-III Function (BCM) — 2007 350Z service manual, Lighting System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnosis part | Diagnosis mode | Description |
|---|---|---|
| INT LAMP | WORK SUPPORT | Changes the setting for each function. |
| INT LAMP | DATA MONITOR | Displays BCM input data in real time. |
| INT LAMP | ACTIVE TEST | Operation of electrical loads can be checked by sending driving signal to them. |

Everyday words: dome light, map light stays on.

# [LT-143] INTERIOR ROOM LAMP › CONSULT-III Function (BCM) › WORK SUPPORT › Display Item List — 2007 350Z service manual, Lighting System

| Item | Description | CONSULT-III |
|---|---|---|
| SET I/L D−UNLCK INTCON | The 30 seconds glowing function interior room lamps and ignition keyhole illumination can be selected when driver door is released (unlocked). | ON/OFF |
| ROOM LAMP ON TIME SET | The time in order to escalate illumination can be adjusted when interior room lamps and ignition keyhole illumination is turned on. | MODE 1 – 7 |
| ROOM LAMP OFF TIME SET | The time in order to diminish illumination can be adjusted when interior room lamps and ignition keyhole illumination is turned off. | MODE 1 – 7 |

Reference between “MODE” and “TIME” for “TURN ON/OFF”

|  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|
| MODE | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Time (sec.) | 0.5 | 1 | 2 | 3 | 4 | 5 | 0 |

Everyday words: dome light, map light stays on.

# [LT-143] INTERIOR ROOM LAMP › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List — 2007 350Z service manual, Lighting System

| Monitor item | Contents |
|---|---|
| IGN ON SW “ON/OFF” | Displays “IGN position (ON)/OFF, ACC position (OFF)” judged from ignition switch signal. |
| KEY ON SW “ON/OFF” | Displays “Key inserted (ON)/key removed (OFF)” status judged from key switch signal. |
| DOOR SW - DR “ON/OFF” | Displays status of driver door as judged from driver door switch signal. (Door is open: ON/Door is closed: OFF) |
| DOOR SW - AS “ON/OFF” | Displays “Door open (ON)/Door closed (OFF)” status, determined from passenger door switch signal. |
| DOOR SW - RR NOTE “OFF” | — |
| DOOR SW - RL NOTE “OFF” | — |
| BACK DOOR SW “ON/OFF” | • Displays status of back door as judged from back door switch signal. (Coupe models) • Displays status of rear trunk hood as judged from trunk lamp switch signal. (Roadster models) |

Everyday words: dome light, map light stays on.

# [LT-143] INTERIOR ROOM LAMP › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Monitor item | Contents |
|---|---|
| KEY CYL LK - SW “ON/OFF” | Displays “Door locked (ON) status, determined from key cylinder lock switch in driver door. |
| KEY CYL UN - SW “ON/OFF” | Displays “Door unlocked (OFF) status, determined from key cylinder lock switch in driver door. |
| CDL LOCK SW “ON/OFF” | Displays “Door locked (ON)/Door unlocked (OFF) status, determined from locking detection switch in driver door. |
| CDL UNLOCK SW “ON/OFF” | Displays “Door unlocked (OFF)” status, determined from locking detection switch in passenger door. |
| KEYLESS LOCK “ON/OFF” | Displays “Locked (ON)/Other (OFF)” status, determined from lock signal. |
| KEYLESS UNLOCK “ON/OFF” | Displays “Unlocked (ON)/Other (OFF)” status, determined from unlock signal. |

**NOTE:**
This item is displayed, but cannot be monitored.

# [LT-144] INTERIOR ROOM LAMP › CONSULT-III Function (BCM) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Lighting System

| Test item | Description |
|---|---|
| INT LAMP | Map lamp can be operated by any ON−OFF operations. |
| IGN ILLUM NOTE | — |
| STEM LAMP TEST NOTE | — |
| LUGGAGE LAMP TEST | • Luggage room lamp can be operated by any ON−OFF operations. (Coupe models) • Trunk room lamp can be operated by any ON−OFF operations. (Roadster models) |

**NOTE:**
This item is displayed, but cannot be tested.

Everyday words: dome light, map light stays on.

# [LT-144] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 1. CHECK BETWEEN EACH SWITCH AND BCM — 2007 350Z service manual, Lighting System

1. Select "INT LAMP" of BCM data monitor item.
2. Make sure switches listed in display item list turn ON-OFF linked with switch operation. Refer to LT-143, "Display Item List"  for switches and their functions.
OK or NG
  OK    >> GO TO 2.
  NG    >> Inspect malfunctioning switch system.

Everyday words: dome light, map light stays on.

# [LT-144] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 2. CHECK BETWEEN BCM AND MAP LAMP — 2007 350Z service manual, Lighting System

1. Select "INT LAMP" of BCM active test item.
2. With operating the test item, check the map lamp operation (When map lamp switch is in DOOR position).
        **Map lamp should operate.**
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> GO TO 3.

Everyday words: dome light, map light stays on.

# [LT-144] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 3. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch ON.
[Figure SKIB7672E. Text in the figure: H.S..]
2. Check voltage between map lamp harness connector and ground.

| Terminal |  |  | Voltage (Approx.) |
|---|---|---|---|
| (+) |  | (-) | Voltage (Approx.) |
| Map lamp connector | Terminal | (-) | Voltage (Approx.) |
| R52 | 3 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 4.

Everyday words: dome light, map light stays on.

# [LT-145] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 4. CHECK MAP LAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIB5070E. Text in the figure: DISCONNECT; H.S.; Map lamp; BCM connector; connector.]
2. Disconnect BCM connector and map lamp connector.
3. Check continuity between BCM harness connector and map lamp harness connector.

| Terminals |  |  |  | Continuity |
|---|---|---|---|---|
| BCM |  | Map lamp | Map lamp | Continuity |
| Connector | Terminal | Connector | Terminal | Continuity |
| M91 | 41 | R52 | 3 | Yes |

OK or NO
  OK    >> GO TO 5.
  NG    >> Repair harness or connector.

Everyday words: dome light, map light stays on.

# [LT-145] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 5. CHECK SHORT CIRCUIT — 2007 350Z service manual, Lighting System

Check continuity between map lamp harness connector and ground.
[Figure PKIA6053E. Text in the figure: DISCONNECT; H.S.; Map lamp; connector.]

| Map lamp connector | Terminal | Ground | Continuity |
|---|---|---|---|
| R52 | 3 | Ground | No |

OK or NG
  OK    >> Replace BCM if map lamp does not work after setting
          the connector again. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Repair harness or connector.

Everyday words: dome light, map light stays on.

# [LT-145] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 6. CHECK MAP LAMP — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure SKIB7673E. Text in the figure: T.S..]
2. Disconnect map lamp connector.
3. Check continuity between map lamp.

| Terminal |  | Condition | Continuity |
|---|---|---|---|
| Map lamp |  | Condition | Continuity |
| 3 | 2 | Map lamp switch is DOOR. | Yes |
| 3 | 2 | Map lamp switch is OFF. | No |

OK or NG
  OK    >> GO TO 7.
  NG    >> Replace map lamp.

Everyday words: dome light, map light stays on.

# [LT-146] INTERIOR ROOM LAMP › Map Lamp Control Does Not Operate (Coupe models) › 7. CHECK MAP LAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Disconnect BCM connector.
[Figure PKIB5071E. Text in the figure: DISCONNECT; H.S.; BCM connector; Map lamp connector.]
2. Check continuity between BCM harness connector and map lamp harness connector.

| Terminals |  |  |  | Continuity |
|---|---|---|---|---|
| BCM |  | Map lamp | Map lamp | Continuity |
| Connector | Terminal | Connector | Terminal | Continuity |
| M91 | 48 | R52 | 2 | Yes |

OK or NO
  OK    >> Replace BCM if map lamp does not work after setting
          the connector again. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Repair harness or connector.

Everyday words: dome light, map light stays on.
