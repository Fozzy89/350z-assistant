# [WW-36 to WW-42] REAR WIPER AND WASHER SYSTEM — Components Parts and Harness Connector Location — 2007 350Z service manual, Wiper, Washer and Horn — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WW (Wiper, Washer and Horn), WW-36 to WW-42 (WW.pdf pages 36–42), parts group 28710, Revision: 2006 November. Part 1 of 3 of the topic “REAR WIPER AND WASHER SYSTEM”.

In this file: Components Parts and Harness Connector Location (WW-36); System Description (WW-36); Wiring Diagram — WIP/ R — (WW-38); Terminals and Reference Values for BCM (WW-40); How to Proceed With Trouble Diagnosis (WW-41); Preliminary Check (WW-42).

# [WW-36] REAR WIPER AND WASHER SYSTEM › Components Parts and Harness Connector Location — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIB2147E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: View with dash side LH removed; IPDM E/R; Fuse block(J/B); Hood; E8; /opener handle; BCM (Body; Dáta link; Fuse, fusible link; control module); connector; and relay box; 060; M91; B83; M8; Combination switch; (Lighting switch) M29; (Wiper switch) M29; VOV; -10A; 888; Rear wiper motor; D106; IPDM E/R fuse layout; 10A; 40A; 31323334; 35363738; Fuse block (J/B); Fuse, fusible link and relay box; fuse layout; Front.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-36] REAR WIPER AND WASHER SYSTEM › System Description — 2007 350Z service manual, Wiper, Washer and Horn

• Wiper switch (combination switch) is composed of a combination of 5 output terminals and 5 input terminals. Terminal combination status is read by BCM when switch is turned ON.
• BCM (body control module) controls rear wiper ON and INT (intermittent) operation.
**OUT LINE**
Power is supplied at all times
• through 40 A fusible link (letter F, located in fuse, fusible link and relay box)
• to BCM terminal 55,
• through 10 A fuse [No. 18, located in fuse block (J/B)]
• to BCM terminal 42.
When ignition switch is in ON or START position, power is supplied
• through 10 A fuse [No. 1, located in fuse block (J/B)]
• to BCM terminal 38,
• through 10 A fuse (No. 84, located in IPDM E/R)
• through IPDM E/R terminal 44
• to rear washer pump terminal 2.
Ground is supplied
• to BCM terminal 52
• through grounds M30 and M66,

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-37] REAR WIPER AND WASHER SYSTEM › System Description › OUT LINE (continued) — 2007 350Z service manual, Wiper, Washer and Horn

• to combination switch terminal 12
• through grounds M30 and M66.
**Rear Wiper Operation**
When wiper switch is in rear wiper ON position, BCM detect rear wiper ON signal by BCM wiper switch reading function. BCM operate rear wiper motor, power is supplied
• through BCM terminal 70
• to rear wiper motor 4.
Ground is supplied
• to rear wiper motor terminal 1
• through grounds B5, B6, D105 and T14.
With power and ground is supplied, rear wiper operates.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-37] REAR WIPER AND WASHER SYSTEM › System Description › OUT LINE › Intermittent Operation — 2007 350Z service manual, Wiper, Washer and Horn

The rear wiper motor operates wiper arms at low speed approximately every 7 seconds. When wiper switch is in rear wiper INT position, BCM detect rear wiper INT signal by BCM wiper switch reading function. (Refer to WW-7, "COMBINATION SWITCH READING FUNCTION" ) BCM operate rear wiper motor, power is supplied
• through BCM terminal 70
• to rear wiper motor 4.
Ground is supplied
• to rear wiper motor terminal 1
• through grounds B5, B6, D105 and T14.
With power and ground is supplied, rear wiper operates at intermittent.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-37] REAR WIPER AND WASHER SYSTEM › System Description › OUT LINE › Auto Stop Operation — 2007 350Z service manual, Wiper, Washer and Horn

With rear wiper switch turned OFF, rear wiper motor will continue to operate until wiper arm reaches rear wiper stopper. Then wiper motor turns the other way and wiper arm moves once until wiper arm reaches stopper.
**Washer Operation**
When wiper switch is in rear wiper washer position, BCM detect rear wiper washer signal by BCM wiper switch reading function (Refer to WW-7, "COMBINATION SWITCH READING FUNCTION" ), and combination switch (wiper switch) ground is supplied
• to rear washer pump terminal 1
• through combination switch terminal 13
• to combination switch terminal 12
• through grounds M30 and M66.
With ground is supplied, rear washer pump is operated. When BCM detects that rear washer pump has operated for 0.4 seconds or longer, BCM operates rear wiper motor low speed. When BCM detects washer switch is OFF, low speed operation cycles approximately 3 times and then stops.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-37] REAR WIPER AND WASHER SYSTEM › System Description › BCM WIPER SWITCH READING FUNCTION — 2007 350Z service manual, Wiper, Washer and Horn

Refer to WW-7, "COMBINATION SWITCH READING FUNCTION" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-38] REAR WIPER AND WASHER SYSTEM › Wiring Diagram — WIP/ R — — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5739E. Text read from the wiring diagram (labels only, connections are in the drawing): WW-WIP/R-01; BATTERY; IGNITION SWITCH; ON OR START; IPDM E/R; FUSE; (INTELLIGENT; POWER; REFER TO PG-POWER.; 40A; 10A; BLOCK; DISTRIBUTION; 18; (J/B); 84; MODULE; M4; ROOM); ENGINE; 1A; 15A; 44; E8; GY; OR; REAR; WASHER; PUMP; 28; E108; TO EC-; 71G; M15; ■ G; IG; MAIN; LG/BI; 8G; LG/B; PAGE; NEXT; W/L; 55; 42;

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-38] REAR WIPER AND WASHER SYSTEM › Wiring Diagram — WIP/ R — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5739E, text continued: 38; (F/L); BAT; (FUSE); IGN; BCM; (BODY CONTROL; MODULE); REAR WIPER; M90; M91; B83; MOTOR OUTPUT; 70; AUTO STOP; 59; SB; B38; D101; MOVE; STOP; WIPER; MOTOR; D106; D102; B39; B43; T1; D105; B6; B5; T14; REFER TO THE FOLLOWING.; 37; 36; 35; 34; 33; H.S.; JUNCTION (SMJ); -SUPER MULTIPLE; 43; 4241; 40; 39;
[Wiring diagram TKWT5739E, text continued: -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL UNITS.]

# [WW-39] REAR WIPER AND WASHER SYSTEM › Wiring Diagram — WIP/ R — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT4008E. Text read from the wiring diagram (labels only, connections are in the drawing): WW-WIP/R-02; :DATA LINE; PRECEDING; LG/B; PAGE; 13; IGN; (RR WASHER; PUMP); COMBINATION; SWITCH; OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT; INPUT; M29; GND; 10; 12; W/R; W/G; W/L; G/B; Y/G; Y/R; PU/W; L/WV; GY; L/W; 36; 35; 34; 33; 32; COMBI; SW; BCM; (BODY; CONTROL; MODULE); CAN-H; CAN-L; M90; M91; 39; 40; 52;
[Wiring diagram TKWT4008E, text continued: TO LAN-CAN; 14; DATA LINK; CONNECTOR; M8; M30; M66; REFER TO THE FOLLOWING.; 16151413121110; -ELECTRICAL; 21; 11; UNITS.]

# [WW-40] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM — 2007 350Z service manual, Wiper, Washer and Horn

**CAUTION:**
• Check combination switch system terminal waveform under the loaded condition with lighting switch, turn signal switch and wiper switch OFF not to be fluctuated by overloaded.
• Turn wiper dial position to 4 except when checking waveform or voltage of wiper dial position. Wiper dial position can be confirmed on CONSULT-III. Refer to WW-43, "DATA MONITOR" .

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | Approx. 0 V |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-40] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Rear washer switch | [Figure PKIB4959J] Approx. 1.0 V |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Rear wiper switch ON | [Figure PKIB4955J] Approx. 0.8 v |

# [WW-40] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | Approx. 0 V |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Rear wiper switch INT | [Figure PKIB4959J] Approx. 1.0 V |

# [WW-40] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] Approx. 7.2 V |
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Rear wiper switch INT | [Figure PKIB4958J] Approx. 1.2 V |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4955J. Text in the figure: (V); 1050; 10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); +10ms.]

# [WW-41] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] Approx. 7.2 V |
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Rear washer switch | [Figure PKIB4958J] Approx. 1.2 V |
| 38 | W/L | Ignition switch (ON) | ON | — |  | Battery voltage |
| 39 | L | CAN − H | — | — |  | — |
| 40 | P | CAN − L | — | — |  | — |
| 42 | GY | Battery power supply | OFF | — |  | Battery voltage |

# [WW-41] REAR WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 52 | B | Ground | ON | — |  | Approx. 0 V |
| 55 | R | Battery power supply | OFF | — |  | Battery voltage |
| 59 | OR | Rear wiper auto stop signal | ON | Rear wiper operates |  | Approx. 0 V |
| 59 | OR | Rear wiper auto stop signal | ON | Rear wiper does not operate |  | Battery voltage |
| 70 | SB | Rear wiper motor output signal | ON | Rear wiper operates |  | Battery voltage |
| 70 | SB | Rear wiper motor output signal | ON | Rear wiper does not operate |  | Approx. 0 V |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); +10ms.]

# [WW-41] REAR WIPER AND WASHER SYSTEM › How to Proceed With Trouble Diagnosis — 2007 350Z service manual, Wiper, Washer and Horn

1. Confirm the symptoms and customer complaint.
2. Understand operation description and function description. Refer to WW-36, "System Description" .
3. Perform preliminary check. Refer to WW-42, "Preliminary Check" .
4. Check symptom and repair or replace the cause of malfunction.
5. Does rear wiper and washer operate normally? If YES, GO TO 6. If NO, GO TO 4.
6. INSPECTION END

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-42] REAR WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK — 2007 350Z service manual, Wiper, Washer and Horn

Check for blown fuses and fusible link.

| Unit | Power source | Fuse and fusible link No. |
|---|---|---|
| Rear washer pump | Ignition ON or START | 84 |
| BCM | Ignition ON or START | 1 |
| BCM | Battery | F |
| BCM | Battery | 18 |

Refer to WW-38, "Wiring Diagram — WIP/ R —" . OK or NG
  OK    >> GO TO 2.
  NG    >> If fuse is blown, be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-
          4, "POWER SUPPLY ROUTING CIRCUIT" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-42] REAR WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure PKIB5199E. Text in the figure: COFF; H.S.; BCM connector.]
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

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-42] REAR WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

Check continuity between BCM and ground.
[Figure PKIB5198E. Text in the figure: H.S.; BCM connector.]

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M91 | 52 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.
