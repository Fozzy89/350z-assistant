# [LT-77 to LT-83] TURN SIGNAL AND HAZARD WARNING LAMPS — Terminals and Reference Values for BCM — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-77 to LT-83 (LT.pdf pages 77–83), parts group 26120, Revision: 2006 November. Part 2 of 3 of the topic “TURN SIGNAL AND HAZARD WARNING LAMPS”.

In this file: Terminals and Reference Values for BCM (LT-77); How to Proceed With Trouble Diagnosis (LT-78); Preliminary Check (LT-79); CONSULT-III Function (BCM) (LT-80); Turn Signal Lamp Does Not Operate (LT-81); Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate (LT-82); Turn Signal Indicator Lamp Does Not Operate (LT-83); Bulb Replacement (Front Turn Signal Lamp) (LT-83).

# [LT-77] TURN SIGNAL AND HAZARD WARNING LAMPS › Terminals and Reference Values for BCM — 2007 350Z service manual, Lighting System

**CAUTION:**
• Check combination switch system terminal waveform under the loaded condition with lighting switch, turn signal switch and wiper switch OFF not to be fluctuated by overloaded.
• Turn wiper dial position to 4 except when checking waveform or voltage of wiper dial position. Wiper dial position can be confirmed on CONSULT-III. Refer to LT-91, "DATA MONITOR" .

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 2 | GY | Combination switch input 5 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | Approx. 0 V |
| 2 | GY | Combination switch input 5 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Turn signal switch to right | [Figure PKIB4959J] Approx. 1.0 V |

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-77] TURN SIGNAL AND HAZARD WARNING LAMPS › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 3 | L/W | Combination switch input 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | Approx. 0 V |
| 3 | L/W | Combination switch input 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Turn signal switch to left | [Figure PKIB4959J] Approx. 1.0 V |
| 11 | LG | Ignition switch (ACC) | ACC | — |  | Battery voltage |

# [LT-77] TURN SIGNAL AND HAZARD WARNING LAMPS › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 29 | G/R | Hazard signal | OFF | Hazard switch | OFF | Battery voltage |
| 29 | G/R | Hazard signal | OFF | Hazard switch | ON | Approx. 0 V |
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] Approx. 7.2 V |

# [LT-77] TURN SIGNAL AND HAZARD WARNING LAMPS › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Turn signal switch to right • Turn signal switch to left | [Figure PKIB4958J] Approx. 1.2 V |
| 38 | W/L | Ignition switch (ON) | ON | — |  | Battery voltage |
| 39 | L | CAN − H | — | — |  | — |
| 40 | P | CAN − L | — | — |  | — |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); 10ms.]

# [LT-78] TURN SIGNAL AND HAZARD WARNING LAMPS › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Lighting System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 42 | GY | Battery power supply | OFF | — |  | Battery voltage |
| 45 | G/W | Turn signal (left) | ON | Combination switch | Turn left ON | [Figure SKIA3009J] |
| 46 | PU/W | Turn signal (right) | ON | Combination switch | Turn right ON | [Figure SKIA3009J] |
| 52 | B | Ground | ON | — |  | Approx. 0V |
| 55 | R | Battery power supply | OFF | — |  | Battery voltage |

[Figure SKIA3009J. Text in the figure: (V); 500 ms.]
[Figure SKIA3009J. Text in the figure: (V); 500 ms.]

# [LT-78] TURN SIGNAL AND HAZARD WARNING LAMPS › How to Proceed With Trouble Diagnosis — 2007 350Z service manual, Lighting System

1. Confirm the symptom or customer complaint.
2. Understand operation description and function description. Refer to LT-65, "System Description" .
3. Perform preliminary check. Refer to LT-79, "Preliminary Check" .
4. Check symptom and repair or replace the cause of malfunction.
5. Do turn signal and hazard warning lamps operate normally? If YES, GO TO 6. If NO, GO TO 4.
6. INSPECTION END

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-79] TURN SIGNAL AND HAZARD WARNING LAMPS › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK — 2007 350Z service manual, Lighting System

Check for blown fuses and fusible link.

| UNIT | POWER SOURCE | Fuse and fusible link No. |
|---|---|---|
| BCM | Battery | F |
| BCM | Battery | 18 |
| BCM | Ignition switch ON or START position | 1 |
| BCM | Ignition switch ACC or ON position | 6 |

Refer to LT-69, "Wiring Diagram — TURN —" . OK or NG
  OK    >> GO TO 2.
  NG    >> If fuse is blown, be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-
          4, "POWER SUPPLY ROUTING CIRCUIT" .

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-79] TURN SIGNAL AND HAZARD WARNING LAMPS › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIB5199E. Text in the figure: COFF; ON; H.S.; BCM connector.]
2. Disconnect BCM connectors.
3. Check voltage between BCM harness connector terminals and ground.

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

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-79] TURN SIGNAL AND HAZARD WARNING LAMPS › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Lighting System

Check continuity between BCM harness connector terminal and ground.
[Figure PKIB5198E. Text in the figure: H.S.; BCM connector.]

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M91 | 52 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-80] TURN SIGNAL AND HAZARD WARNING LAMPS › CONSULT-III Function (BCM) — 2007 350Z service manual, Lighting System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnosis part | Diagnosis mode | Description |
|---|---|---|
| FLASHER | DATA MONITOR | Displays BCM input data in real time. |
| FLASHER | ACTIVE TEST | Operation of electrical loads can be checked by sending driving signal to them. |

**DATA MONITOR**
**Display Item List**

| Monitor item | Contents |
|---|---|
| IGN ON SW “ON/OFF” | Displays “IGN position (ON)/OFF, ACC position (OFF)” judged from ignition switch signal. |
| HAZARD SW “ON/OFF” | Displays “Hazard ON (ON)/Hazard OFF (OFF)” status, determined from hazard switch signal. |
| TURN SIGNAL R “ON/OFF” | Displays “Turn right (ON)/Other (OFF)” status, determined from lighting switch signal. |

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-80] TURN SIGNAL AND HAZARD WARNING LAMPS › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Monitor item | Contents |
|---|---|
| TURN SIGNAL L “ON/OFF” | Displays “Turn left (ON)/Other (OFF)” status, determined from lighting switch signal. |
| BRAKE SW NOTE “OFF” | — |

**NOTE:**
This item is displayed, but cannot be monitored.
**ACTIVE TEST**
**Display Item List**

| Test item | Description |
|---|---|
| FLASHER | With a certain operation (OFF, RH, LH), turn signal lamp can be operated. |

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-81] TURN SIGNAL AND HAZARD WARNING LAMPS › Turn Signal Lamp Does Not Operate › 1. CHECK BULB — 2007 350Z service manual, Lighting System

Check bulb standard of each turn signal lamp is correct. OK or NG
  OK    >> GO TO 2.
  NG    >> Replace turn signal lamp bulb.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-81] TURN SIGNAL AND HAZARD WARNING LAMPS › Turn Signal Lamp Does Not Operate › 2. CHECK COMBINATION SWITCH INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "TURN SIGNAL R" and "TURN SIGNAL L" of BCM data monitor item.
2. With operating the lighting switch, check the monitor status.
        **When lighting switch is    : TURN SIGNAL R ON**
        **TURN RH position**
        **When lighting switch is    : TURN SIGNAL L ON**
        **TURN LH position**
  CHECK COMBINATION SWITCH
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Check combination switch (lighting switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-81] TURN SIGNAL AND HAZARD WARNING LAMPS › Turn Signal Lamp Does Not Operate › 3. ACTIVE TEST — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Select "FLASHER" of BCM active test item.
2. With operating the test item, check the turn signal lamp operation.
        **Turn signal lamp should operate.**
  GO TO 4
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> GO TO 4.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-81] TURN SIGNAL AND HAZARD WARNING LAMPS › Turn Signal Lamp Does Not Operate › 4. CHECK SHORT CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIB5067E. Text in the figure: DISCONNECT; H.S.; BCM connector; 4546.]
2. Disconnect BCM connector and all turn signal lamp connectors.
3. Check continuity (short circuit) between BCM harness connector and ground.

| BCM connector |  | Terminal | Ground | Continuity |
|---|---|---|---|---|
| RH | M91 | 46 | Ground | No |
| LH | M91 | 45 | Ground | No |

OK or NG
  OK    >> Replace BCM if turn signal lamps does not work after
          setting the connector again. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Repair harness or connector.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-82] TURN SIGNAL AND HAZARD WARNING LAMPS › Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate › 1. CHECK BULB — 2007 350Z service manual, Lighting System

Make sure bulb standard of each turn signal lamp is correct. OK or NG
  OK    >> GO TO 2.
  NG    >> Replace bulb.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-82] TURN SIGNAL AND HAZARD WARNING LAMPS › Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate › 2. CHECK HAZARD SWITCH INPUT SIGNAL — 2007 350Z service manual, Lighting System

With CONSULT-III
1. Select "HAZARD SW" of BCM data monitor item.
2. With operating the hazard switch, check the monitor status.
        **When hazard switch is ON : HAZARD SW ON position**
  Without CONSULT-III
Check voltage between hazard switch harness connector and ground.
[Figure PKIB5184E. Text in the figure: H.S.; Hazard switch connector.]

| Terminal |  |  | Condition | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  | (-) | Condition | Voltage (Approx.) |
| Hazard switch connector | Terminal | (-) | Condition | Voltage (Approx.) |
| M98 | 2 | Ground | Hazard switch is ON | 0V |
| M98 | 2 | Ground | Hazard switch is OFF | 5V |

OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installa-
          tion of BCM" .
  NG    >> GO TO 3.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-82] TURN SIGNAL AND HAZARD WARNING LAMPS › Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate › 3. CHECK HAZARD SWITCH CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA7018E. Text in the figure: DISCONNECT; H.S.; BCM connector; Hazard switch; connector.]
2. Disconnect BCM connector and hazard switch connector.
3. Check continuity BCM harness connector and hazard switch harness connector.

| Terminals |  |  |  | Continuity |
|---|---|---|---|---|
| BCM |  | Hazard switch | Hazard switch | Continuity |
| Connector | Terminal | Connector | Terminal | Continuity |
| M90 | 29 | M98 | 2 | Yes |

OK or NG
  OK    >> GO TO 4.
  NG    >> Repair harness or connector.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-83] TURN SIGNAL AND HAZARD WARNING LAMPS › Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate › 4. CHECK GROUND — 2007 350Z service manual, Lighting System

Check continuity hazard switch harness connector and ground.
[Figure SKIA8972E. Text in the figure: DISCONNECT; H.S.; Hazard switch connector.]

| Hazard switch connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M98 | 1 | Ground | Yes |

OK or NG
  OK    >> GO TO 5.
  NG    >> Repair harness or connector.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-83] TURN SIGNAL AND HAZARD WARNING LAMPS › Hazard Warning Lamp Does Not Operate But Turn Signal Lamp Operate › 5. CHECK HAZARD SWITCH — 2007 350Z service manual, Lighting System

Check continuity hazard switch.
[Figure PKIA4601E. Text in the figure: DISCONNECT; T.S.; Hazard switch.]

| Terminal |  | Condition | Continuity |
|---|---|---|---|
| Hazard switch |  | Condition | Continuity |
| 1 | 2 | Hazard switch is ON. | Yes |
| 1 | 2 | Hazard switch is OFF. | No |

OK or NG
  OK    >> Replace BCM if turn signal lamps does not work after
          setting the connector again. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Replace hazard switch.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-83] TURN SIGNAL AND HAZARD WARNING LAMPS › Turn Signal Indicator Lamp Does Not Operate › 1. CHECK BULB — 2007 350Z service manual, Lighting System

Check bulb of turn signal indicator lamp in combination meter. OK or NG
  OK    >> Replace combination meter.
  NG    >> Replace indicator bulb.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-83] TURN SIGNAL AND HAZARD WARNING LAMPS › Bulb Replacement (Front Turn Signal Lamp) — 2007 350Z service manual, Lighting System

Refer to LT-28, "Bulb Replacement" .

Everyday words: blinker fast flashing, blinker not working, hazards.
