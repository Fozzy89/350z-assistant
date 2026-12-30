# [LT-47 to LT-54] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - — Terminals and Reference Values for IPDM E/R — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-47 to LT-54 (LT.pdf pages 47–54), parts group 26010, Revision: 2006 November. Part 3 of 5 of the topic “HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM -”.

In this file: Terminals and Reference Values for IPDM E/R (LT-47); How to Proceed With Trouble Diagnosis (LT-47); Preliminary Check (LT-47); CONSULT-III Function (BCM) (LT-49); CONSULT-III Function (IPDM E/R) (LT-50); Daytime Light Control Does Not Operate (LT-51); Headlamp Does Not Change To High Beam (Both Sides) (LT-51).

# [LT-47] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Terminals and Reference Values for IPDM E/R — 2007 350Z service manual, Lighting System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 20 | R/L | Headlamp low (RH) | ON | Lighting switch 2ND position | OFF | Approx. 0 V |
| 20 | R/L | Headlamp low (RH) | ON | Lighting switch 2ND position | ON | Battery voltage |
| 27 | BR | Headlamp high (RH) | ON | Lighting switch HIGH or PASS position | OFF | Approx. 0 V |
| 27 | BR | Headlamp high (RH) | ON | Lighting switch HIGH or PASS position | ON | Battery voltage |
| 28 | R/Y | Headlamp high (LH) | ON | Lighting switch HIGH or PASS position | OFF | Approx. 0 V |
| 28 | R/Y | Headlamp high (LH) | ON | Lighting switch HIGH or PASS position | ON | Battery voltage |

Everyday words: headlight, HID ballast, high beams.

# [LT-47] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Terminals and Reference Values for IPDM E/R (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 30 | R/W | Headlamp low (LH) | ON | Lighting switch 2ND position | OFF | Approx. 0 V |
| 30 | R/W | Headlamp low (LH) | ON | Lighting switch 2ND position | ON | Battery voltage |
| 38 | B | Ground | ON | — |  | Approx. 0 V |
| 48 | L | CAN − H | — | — |  | — |
| 49 | P | CAN − L | — | — |  | — |
| 55 | R/Y | Daytime light relay signal | ON | Lighting switch 1ST position | OFF | Approx. 0 V |
| 55 | R/Y | Daytime light relay signal | ON | Lighting switch 1ST position | ON | Battery voltage |
| 60 | B | Ground | ON | — |  | Approx. 0 V |

# [LT-47] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › How to Proceed With Trouble Diagnosis — 2007 350Z service manual, Lighting System

1. Confirm the symptom or customer complaint.
2. Understand operation description and function description. Refer to LT-32, "System Description" .
3. Perform the preliminary check. Refer to LT-47, "Preliminary Check" .
4. Check symptom and repair or replace the cause of malfunction.
5. Does headlamp operate normally? If YES, GO TO 6. If NO, GO TO 4.
6. INSPECTION END

Everyday words: headlight, HID ballast, high beams.

# [LT-47] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK — 2007 350Z service manual, Lighting System

Check for blown fuses and fusible link.

| UNIT | POWER SOURCE | Fuse and fusible link No. |
|---|---|---|
| BCM | Battery | F |
| BCM | Battery | 18 |
| BCM | Ignition switch ON or START position | 1 |
| BCM | Ignition switch ACC or ON position | 6 |

Everyday words: headlight, HID ballast, high beams.

# [LT-48] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK (continued) — 2007 350Z service manual, Lighting System

| UNIT | POWER SOURCE | Fuse and fusible link No. |
|---|---|---|
| IPDM E/R | Battery | 33 |
| IPDM E/R | Battery | 72 |
| IPDM E/R | Battery | 74 |
| IPDM E/R | Battery | 76 |
| IPDM E/R | Battery | 86 |

Refer to LT-38, "Wiring Diagram — DTRL —" . OK or NG
  OK    >> GO TO 2.
  NG    >> If fuse is blown, be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-
          4, "POWER SUPPLY ROUTING CIRCUIT" .

# [LT-48] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIB5197E. Text in the figure: H.S.; BCM connector.]
2. Disconnect BCM connector.
3. Check voltage between BCM harness connector and ground.

| Terminals |  |  | Ignition switch position |  |  |
|---|---|---|---|---|---|
| (+) |  | (-) | OFF | ACC | ON |
| BCM connector | Terminal | (-) | OFF | ACC | ON |
| M90 | 11 | Ground | Approx. 0 V | Battery voltage | Battery voltage |
| M90 | 38 | Ground | Approx. 0 V | Approx. 0 V | Battery voltage |
| M91 | 42 | Ground | Battery voltage | Battery voltage | Battery voltage |
| M91 | 55 | Ground | Battery voltage | Battery voltage | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-48] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Lighting System

Check continuity between BCM harness connector and ground.
[Figure PKIB5198E. Text in the figure: H.S.; BCM connector.]

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M91 | 52 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-49] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) — 2007 350Z service manual, Lighting System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnosis part | Diagnosis mode | Description |
|---|---|---|
| HEADLAMP | WORK SUPPORT | Changes the setting for each function. |
| HEADLAMP | DATA MONITOR | Displays BCM input data in real time. |
| HEADLAMP | ACTIVE TEST | Operation of electrical loads can be checked by sending drive signal to them. |
| BCM | SELF-DIAG RESULTS | BCM performs self-diagnosis of CAN communication. |
| BCM | CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |

Everyday words: headlight, HID ballast, high beams.

# [LT-49] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) › WORK SUPPORT › Display Item List — 2007 350Z service manual, Lighting System

| Item | Description | CONSULT-III | Factory setting |
|---|---|---|---|
| BATTERY SAVER SET | Exterior lamp battery saver control mode can be changed in this mode. Select exterior lamp battery saver control mode between two ON/OFF. | ON | × |
| BATTERY SAVER SET | Exterior lamp battery saver control mode can be changed in this mode. Select exterior lamp battery saver control mode between two ON/OFF. | OFF | — |

Everyday words: headlight, HID ballast, high beams.

# [LT-49] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List — 2007 350Z service manual, Lighting System

| Monitor item | Contents |
|---|---|
| IGN ON SW “ON/OFF” | Displays “IGN position (ON)/OFF, ACC position (OFF)” judged from the ignition switch signal. |
| ACC ON SW “ON/OFF” | Displays “ACC (ON)/OFF, Ignition OFF (OFF)” status judged from ignition switch signal. |
| HI BEAM SW “ON/OFF” | Displays status (high beam switch: ON/Others: OFF) of high beam switch judged from lighting switch signal. |
| HEAD LAMP SW 1 “ON/OFF” | Displays status (headlamp switch 1: ON/Others: OFF) of headlamp switch 1 judged from lighting switch signal. |
| HEAD LAMP SW 2 “ON/OFF” | Displays status (headlamp switch 2: ON/Others: OFF) of headlamp switch 2 judged from lighting switch signal. |
| LIGHT SW 1 ST “ON/OFF” | Displays status (lighting switch 1ST or 2ND position: ON/Others: OFF) of lighting switch judged from lighting switch signal. |

Everyday words: headlight, HID ballast, high beams.

# [LT-49] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Monitor item | Contents |
|---|---|
| PASSING SW “ON/OFF” | Displays status (flash-to-pass switch: ON/Others: OFF) of flash-to-pass switch judged from lighting switch signal. |
| FR FOG SW NOTE “ON/OFF” | — |
| DOOR SW - DR “ON/OFF” | Displays status of driver door as judged from driver door switch signal. (Door is open: ON/ Door is closed: OFF) |
| DOOR SW - AS “ON/OFF” | Displays status of passenger door as judged from passenger door switch signal. (Door is open: ON/Door is closed: OFF) |
| DOOR SW - RR NOTE “OFF” | — |
| DOOR SW - RL NOTE “OFF” | — |
| BACK DOOR SW “ON/OFF” | • Displays status of back door as judged from back door switch signal. (Coupe models) • Displays status of rear trunk hood as judged from trunk lamp switch signal. (Roadster models) |

# [LT-49] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Monitor item | Contents |
|---|---|
| TURN SIGNAL R “ON/OFF” | Displays status (Turn right: ON/Others: OFF) as judged from lighting switch signal. |
| TURN SIGNAL L “ON/OFF” | Displays status (Turn left: ON/Others: OFF) as judged from lighting switch signal. |
| ENGINE RUN “ON/OFF” | Displays status (engine running: ON/ engine stopped: OFF) of engine judged from engine run signal. |
| PKB SW “ON/OFF” | Displays status (parking brake released: ON/ parking brake applied: OFF) of parking brake switch judged from parking brake switch signal. |
| CARGO LAMP SW NOTE “OFF” | — |

**NOTE:**
This item is displayed, but cannot be monitored.

# [LT-50] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (BCM) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Lighting System

| Test item | Description |
|---|---|
| TAIL LAMP | Allows tail lamp relay to operate by switching ON−OFF. |
| HEAD LAMP | Allows headlamp relay to operate by switching ON−OFF. |
| FR FOG LAMP NOTE | — |
| CORNERING LAMP NOTE | — |
| DAYTIME RUNNING LIGHT | Allows headlamp low relay and daytime light relay to operate switching ON−OFF. |

**NOTE:**
This item is displayed, but cannot be tested.

Everyday words: headlight, HID ballast, high beams.

# [LT-50] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (IPDM E/R) — 2007 350Z service manual, Lighting System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| Check Item, Diagnosis Mode | Description |
|---|---|
| SELF-DIAG RESULTS | Refer to PG-18, "SELF-DIAG RESULTS" . |
| DATA MONITOR | The input/output data of IPDM E/R is displayed in real time. |
| CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |
| ACTIVE TEST | IPDM E/R sends a drive signal to electronic components to check their operation. |

Everyday words: headlight, HID ballast, high beams.

# [LT-50] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Signals, Main Signals, Selection From Menu — 2007 350Z service manual, Lighting System

| Item name | CONSULT-III screen display | Display or unit | Monitor item selection |  |  | Description |
|---|---|---|---|---|---|---|
| Item name | CONSULT-III screen display | Display or unit | ALL SIG- NALS | MAIN SIGNALS | SELECTION FROM MENU | Description |
| Position lights request | TAIL&CLR REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Headlamp low beam request | HL LO REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Headlamp high beam request | HL HI REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Daytime running light request | DTRL REQ | ON/OFF | × |  | × | Signal status input from BCM |

**NOTE:**
Perform monitoring of IPDM E/R data with ignition switch ON. When ignition switch is at ACC, the display may not be correct.

Everyday words: headlight, HID ballast, high beams.

# [LT-50] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › CONSULT-III Function (IPDM E/R) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Lighting System

| Test item | CONSULT-III screen display | Description |
|---|---|---|
| Tail lamp relay output | TAIL LAMP | Allows tail lamp relay to operate by switching operation ON−OFF at your option. |
| Headlamp relay (HI, LO) output | LAMPS | Allows headlamp relay (HI, LO) to operate by switching operation (OFF, HI ON, LO ON) at your option (Headlamp high beam repeats ON−OFF every 1 second). |

Everyday words: headlight, HID ballast, high beams.

# [LT-51] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Daytime Light Control Does Not Operate — 2007 350Z service manual, Lighting System

**NOTE:**
Check if parking, license plate, side marker, tail lamps and head lamps low operates normally.

Everyday words: headlight, HID ballast, high beams.

# [LT-51] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Daytime Light Control Does Not Operate › 1. ACTIVE TEST — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Select "DAYTIME RUNNING LIGHT" of BCM active test item.
2. With operating the test item, check the headlamp low beam, parking, license plate and tail lamps operate.
        **Headlamp low beam, parking, license plate and tail lamps should operate.**
OK or NG
  OK    >> GO TO 2.
  NG    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .

Everyday words: headlight, HID ballast, high beams.

# [LT-51] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Daytime Light Control Does Not Operate › 2. CHECK INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "HEAD LAMP" of BCM data monitor item.
2. With the engine running or stop, check the monitor status.
        **Engine running    : ENGINE RUN ON**
        **Engine stop    : ENGINE RUN OFF**
3. With operating the parking brake, check the monitor status.
        **Parking brake ON    : PKB SW ON**
        **Parking brake OFF    : PKB SW OFF**
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Refer to BCS-16, "CAN Communication Inspection Using CONSULT-III (Self-Diagnosis)" .

Everyday words: headlight, HID ballast, high beams.

# [LT-51] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 1. CHECK COMBINATION SWITCH INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "HEAD LAMP" of BCM data monitor item.
2. With operating the lighting switch, check the monitor status.
        **When lighting switch is    : HI BEAM SW ON**
        **HIGH BEAM**
  Without CONSULT-III
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 2.
  NG    >> Check combination switch (lighting switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: headlight, HID ballast, high beams.

# [LT-52] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 2. HEADLAMP ACTIVE TEST — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Select "LAMPS" of IPDM E/R active test item.
2. With operating the test item, check the headlamp high beam operation.
        **Headlamp high beam should operate. (Headlamp high beam repeats ON-OFF every 1 second).**
  IPDM E/R AUTO ACTIVE TEST
1. Start auto active test. Refer to PG-20, "Auto Active Test" .
2. Check that the headlamp high beam operation.
        **Headlamp high beam should operate.**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 4.

Everyday words: headlight, HID ballast, high beams.

# [LT-52] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 3. CHECK IPDM E/R — 2007 350Z service manual, Lighting System

1. Select "HL LO REQ" and "HL HI REQ" of IPDM E/R data monitor item.
2. With operating the lighting switch, check the monitor status
        **When lighting switch is    : HL LO REQ ON**
        **HIGH BEAM    : HL HI REQ ON**
OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .

Everyday words: headlight, HID ballast, high beams.

# [LT-53] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Turn ignition switch OFF.
[Figure PKIA4575E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]
2. Disconnect front combination lamp RH and LH connector.
3. Select "LAMPS" of IPDM E/R active test item
4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.
    **NOTE:**
    Headlamp high beam repeats ON–OFF every 1 second.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 3 | Ground | Battery voltage |
| LH | E40 | 3 | Ground | Battery voltage |

  IPDM E/R AUTO ACTIVE TEST
1. Turn ignition switch OFF.
2. Disconnect front combination lamp RH and LH connector.

Everyday words: headlight, HID ballast, high beams.

(NOT THE END: step 3 and the rest are on [LT-53]. Search for them before giving this procedure.)

# [LT-53] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL (continued) — 2007 350Z service manual, Lighting System

(Steps 1 to 2 come before this, on [LT-53].)

3. Start auto active test. Refer to PG-20, "Auto Active Test" .
4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.
    **NOTE:**
    Headlamp high beam repeats ON–OFF every 1 second.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 3 | Ground | Battery voltage |
| LH | E40 | 3 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [LT-53] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 5. CHECK HEADLAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA4574E. Text in the figure: DISCONNECT; H.S.; T.S.; Front combination lamp; IPDM E/R; connector.]
2. Disconnect IPDM E/R connector.
3. Check continuity between IPDM E/R harness connector and front combination lamp (RH and LH) harness connector.

| Terminals |  |  |  |  | Continuity |
|---|---|---|---|---|---|
| IPDM E/R |  |  | Front combination lamp | Front combination lamp | Continuity |
| Connector |  | Terminal | Connector | Terminal | Continuity |
| RH | E7 | 27 | E24 | 3 | Yes |
| LH | E7 | 28 | E40 | 3 | Yes |

OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-54] HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM - › Headlamp Does Not Change To High Beam (Both Sides) › 6. CHECK HEADLAMP GROUND — 2007 350Z service manual, Lighting System

Check continuity between front combination lamp (RH and LH) harness connector and ground.
[Figure PKIA4907E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]

| Front combination lamp connector |  | Terminal | Ground | Continuity |
|---|---|---|---|---|
| RH | E24 | 4 | Ground | Yes |
| LH | E40 | 4 | Ground | Yes |

OK or NG
  OK    >> Check headlamp harness, connector and bulb.
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.
