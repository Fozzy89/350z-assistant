# [DI-71 to DI-81] WARNING CHIME — System Description — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-71 to DI-81 (DI.pdf pages 71–81), parts group 24814, Revision: 2006 November. Part 1 of 3 of the topic “WARNING CHIME”.

In this file: System Description (DI-71); Component Parts and Harness Connector Location (DI-72); Schematic (DI-73); Wiring Diagram — CHIME — (DI-74); Terminals and Reference Value for BCM (DI-77).

# [DI-71] WARNING CHIME › System Description — 2007 350Z service manual, Driver Information System

• The buzzer for warning chime system is installed in the combination meter.
• The buzzer sounds when the combination meter receives buzzer output signal from each unit through unified meter and A/C amp.
**IGNITION KEY WARNING CHIME**
With the key inserted into the key switch, and the ignition switch in OFF or ACC position, when driver's door is open, the ignition key warning chime sounds.
• BCM detects key inserted into the key switch, ignition switch in OFF or ACC position, and driver side door switch ON. And then, BCM transmits buzzer output signal (ignition key warning chime) to unified meter and A/C amp. with CAN communication.
• Unified meter and A/C amp. transmits buzzer output signal (ignition key warning chime) to combination meter with communication line.
• When combination meter receives buzzer output signal (ignition key warning chime), it sounds the buzzer.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-71] WARNING CHIME › System Description › IGNITION KEY WARNING CHIME (continued) — 2007 350Z service manual, Driver Information System

[Figure PKIC4374E. Text in the figure: IGN; BAT; Key; switch; Key switch; signal; CAN H; Combination meter; Ignition switch; BCM; Unified meter; Communication; CAN L; and A/C amp.; line; Buzzer; Buzzer output; Door switch; (Ignition key warning chime); (Driver side).]
**LIGHT WARNING CHIME**
With ignition switch in OFF or ACC position, drivers door open, and lighting switch in 1ST or 2ND position, the light warning chime will sounds.
• BCM detects ignition switch in OFF or ACC position, driver side door switch ON, and lighting switch in 1ST or 2ND position. And then, BCM transmits buzzer output signal (light warning chime) to unified meter and A/C amp. with CAN communication line.
• Unified meter and A/C amp. transmits buzzer output signal (light warning chime) to combination meter with communication line.
• When combination meter receives buzzer output signal (light warning chime), it sounds the buzzer.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-71] WARNING CHIME › System Description › LIGHT WARNING CHIME (continued) — 2007 350Z service manual, Driver Information System

[Figure PKIC4375E. Text in the figure: IGN; Ignition switch signal; Lighting switch; CAN H; Communication; Combination meter; Combination; position signal; BCM; Unified meter; line; (Lighting switch); switch; CAN L; and A/C amp.; Buzzer; Buzzer output signal; (Light warning chime); Driver side door; Door switch signal.]
**NOTE:**
For further details of combination switch, refer to LT-87, "Combination Switch Reading Function" .

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-72] WARNING CHIME › System Description › SEAT BELT WARNING CHIME — 2007 350Z service manual, Driver Information System

With ignition switch turned ON and driver seat belt unfastened, seat belt warning chime sounds for approximately 6 seconds.
• Combination meter reads a ON/OFF signal from seat belt buckle switch, and transmits seat belt buckle switch signal to unified meter and A/C amp. with communication line.
• BCM receives seat belt buckle switch signal (driver side) from unified meter and A/C amp. with CAN communication line.
• BCM detects ignition switch turned ON and seat belt buckle switch (driver side) ON. And then, BCM transmits buzzer output signal (seat belt warning chime) to unified meter and A/C amp. with CAN communication.
• Unified meter and A/C amp. transmits buzzer output signal (seat belt warning chime) to combination meter with communication line.
• When combination meter receives buzzer output signal (seat belt warning chime), it sounds the buzzer.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-72] WARNING CHIME › System Description › SEAT BELT WARNING CHIME (continued) — 2007 350Z service manual, Driver Information System

[Figure PKIC4373E. Text in the figure: Communication; Seat belt buckle; line; IGN; switch signal; Buzzer output signal; Combination meter; CAN H; (Seat belt warning chime); Unified meter; Buzzer; BCM; CAN L; and A/C amp.; Ignition switch signal; switch (driver side).]

# [DI-72] WARNING CHIME › Component Parts and Harness Connector Location — 2007 350Z service manual, Driver Information System

[Figure SKIA9666E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: View with dash side LH remover; 10A; 40AF; Fuse block(J/B); BCM(Body; control module); Fuse block (J/B) fuse layout; Horn relay Fuse and fusible link box; M90; M91; B83; Key switch; Combination switch; M29; Driver side door switch; B17; Key switch connector; M25; (Lighting switch); Seat belt buckle switch; Combination meter; M19; (driver side) B8; 100; 120; 140—; 160; M49; Unified meter and A/C amp.; M48.]

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-73] WARNING CHIME › Schematic — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT2310E. Text read from the wiring diagram (labels only, connections are in the drawing): To CAN system; UNIFIED METER AND A/C AMP.; CONNECTOR; 21 22; 29 30; LINK; DATA LINE; DATA; COMBINATION; METER; FUSE; 19; UNIFIED METER; CONTROL UNIT; SEAT BELT; BUCKL; CH; SWIT; BUZZER; PRESSURE; IGNITION SWITCH; SENSOR; ON or START; TIRE; REMOTE KEYLESS; ENTRY RECEIVER; 18; 39; 20; DRIVER SIDE; SWITCH; OOR; BCM (BODY CONTROL MODULE); 38; 62; 9 10; COMBINATION SWITCH; 42; 36 35 34 33 32 6; BATTERY; 37; FUSIBLE; 52.]

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-74] WARNING CHIME › Wiring Diagram — CHIME — — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5733E. Text read from the wiring diagram (labels only, connections are in the drawing): DI-CHIME-01; BATTERY; IGNITION SWITCH; ON OR START; FUSE BLOCK; REFER TO PG-POWER.; 40A; 10A; (J/B); 18; 21; M4; M5; 1A; 4B; 15A; GY; PU; TO EC-MAIN; W/L; E108; 71G; M15; DRIVER; KEY; SIDE; INSERTED; SWITCH; OPEN; DOOR; M25; REMOVED; CLOSED; B17; B/R; 55; 42; 37; 38; 62; BAT; KEY SW; IGN; DOOR SW; BCM;

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-74] WARNING CHIME › Wiring Diagram — CHIME — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5733E, text continued: (F/L); (FUSE); (DR); (BODY; MODULE); CONTROL; COMBI; SW; OUTPUT; INPUT; M90; M91; B83; 36; 35; 34; 33; 32; W/R; W/G; G/B; Y/G; Y/R; PU/W; L/W; 10; COMBINATION; M29; REFER TO THE FOLLOWING.; 1312; JUNCTION (SMJ); -SUPER MULTIPLE; 11; BR; -FUSE BLOCK-; JUNCTION BOX (J/B); -ELECTRICAL UNITS.]

# [DI-75] WARNING CHIME › Wiring Diagram — CHIME — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT2312E. Text read from the wiring diagram (labels only, connections are in the drawing): DI-CHIME-02; BATTERY; IGNITION SWITCH; ON OR START; :DATA LINE; 10A; FUSE BLOCK; REFER TO PG-POWER.; 19; 12; (J/B); M4; 8A; 2A; R/W; Y/G; R/WI; NEXT PAGE; 21; 22; BATT; IGN; DATA LINK; UNIFIED; METER AND; CONNECTOR; A/C AMP.; M8; M48; M49; 14; CAN-H; CAN-L; 11; TO; LAN-CAN; 39; 40; BCM; (BODY; KEYLESS; TUNER; MODULE); CONTROL; POWER;

# [DI-75] WARNING CHIME › Wiring Diagram — CHIME — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT2312E, text continued: SENSOR; GND; SUPPLY; SIGNAL; M90; M91; 52; 20; 18; REMOTE; ENTRY; RECEIVER; M30; M66; M78; REFER TO THE FOLLOWING.; 16151413121110; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; UNITS; 10; 23; 24; 25; 26; 27; 28; 1112; 13; 15; 16; 17; 29; 30; 31; 32; 33; 34; 35; 36; H.S.; GY.]

# [DI-76] WARNING CHIME › Wiring Diagram — CHIME — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5734E. Text read from the wiring diagram (labels only, connections are in the drawing): DI-CHIME-03; IGNITION SWITCH; ON OR START; FUSE BLOCK; REFER TO PG-POWER.; 10A; (J/B); 14; M4; 5A; G/Y; PRECEDING; : COUPE MODELS; PAGE; R/W; RS; : ROADSTER MODELS; B:; *1; B/Y:RS; R/G; L/OR; 21; 22; 24; 23; COMBINATION; BUZZER; UNIFIED METER CONTROL UNIT; METER; M19; 10; 11; 12; BR/Y; M12; 48J; 19; BR; B1; TX; RX; UNIFIED; METER); (COMB;

# [DI-76] WARNING CHIME › Wiring Diagram — CHIME — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5734E, text continued: METER AND; A/C AMP.; GND; M48; M49; UN-; SEAT BELT; BUCKLE; (POWER); FASTENED; SWITCH; 29; 30; (DRIVER; SIDE); B8; D102; B61; B43; B39; B/Y; T23; T1; M66; M30; D105; B6; B5; T14; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 20; 18; 17; 16; 15; 13; -FUSE BLOCK-JUNCTION; BOX (J/B); 25; 26; 27; 28; 1112;
[Wiring diagram TKWT5734E, text continued: 31; 32; 33; 34; 35; 36; H.S.; GY.]

# [DI-77] WARNING CHIME › Terminals and Reference Value for BCM — 2007 350Z service manual, Driver Information System

**CAUTION:**
• Check combination switch system terminal waveform under the loaded condition with lighting switch, turn signal switch and wiper switch OFF not to be fluctuated by overloaded.
• Turn wiper dial position to 4 except when checking waveform or voltage of wiper dial position. Wiper dial position can be confirmed on CONSULT-III. Refer to LT-91, "DATA MONITOR"  .

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value (Approx.) |
| 2 | GY | Combination switch input 5 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | 0 V |

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-77] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 2 | GY | Combination switch input 5 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Lighting switch 1ST • Lighting switch HIGH beam (Operates only HIGH beam switch) • Turn signal switch to right | [Figure PKIB4959J] 1.0 V |

# [DI-77] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 2 | GY | Combination switch input 5 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Lighting switch 2ND | [Figure PKIB4953J] 2.0 V |
| 3 | L/W | Combination switch input 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | 0 V |

# [DI-77] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 3 | L/W | Combination switch input 4 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Lighting switch 2ND • Lighting switch PASSING (Operates only PASSING switch) • Turn signal switch to left | [Figure PKIB4959J] 1.0 V |
| 4 | PU/W | Combination switch input 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | 0 V |

# [DI-77] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 4 | PU/W | Combination switch input 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Front wiper switch MIST • Front wiper switch INT • Front wiper switch LO | [Figure PKIB4959J] 1.0 V |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4953J. Text in the figure: M151050; 10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]

# [DI-78] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value (Approx.) |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | 0 V |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch | Any of the conditions below • Front washer switch • Rear washer switch • Wiper intermittent dial position 1 • Wiper intermittent dial position 5 • Wiper intermittent dial position 6 | [Figure PKIB4959J] 1.0 V |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch | Rear wiper switch ON (Wiper intermittent dial position 4) | [Figure PKIB4955J] 0.8 v |

# [DI-78] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | 0 V |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Front wiper switch HI • Rear wiper switch INT • Wiper intermittent dial position 3 | [Figure PKIB4959J] 1.0 V |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 | [Figure PKIB4952J] 1.7 V |

# [DI-78] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 6 • Wiper intermittent dial position 7 | [Figure PKIB4955J] 0.8 V |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4955J. Text in the figure: (V); 1050; +10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4952J. Text in the figure: (V); 151050; 10ms.]
[Figure PKIB4955J. Text in the figure: (V); 1050; +10ms.]

# [DI-79] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value (Approx.) |
| 18 | B | Remote keyless entry receiver (Ground) | — | — |  | Refer to WT-20, "Control Unit Input/Output Signal Standard" . |
| 19 | Y | Remote keyless entry receiver (Power supply) | — | — |  | Refer to WT-20, "Control Unit Input/Output Signal Standard" . |
| 20 | L | Remote keyless entry receiver (Signal) | — | — |  | Refer to WT-20, "Control Unit Input/Output Signal Standard" . |
| 32 | G/B | Combination switch output 5 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] 7.2 V |

# [DI-79] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 32 | G/B | Combination switch output 5 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 • Wiper intermittent dial position 6 • Wiper intermittent dial position 7 | [Figure PKIB4956J] 1.0 V |
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] 7.2 V |

# [DI-79] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch | Any of the conditions below • Lighting switch 1ST (The same result with lighting switch 2ND) • Rear wiper switch INT • Wiper intermittent dial position 1 • Wiper intermittent dial position 5 • Wiper intermittent dial position 6 | [Figure PKIB4958J] 1.2 V |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4956J. Text in the figure: (V); 1050; HHTT; +10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); 151050; 10ms.]

# [DI-80] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value (Approx.) |
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] 7.2 V |
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch | Any of the conditions below • Lighting switch 2ND • Lighting switch HI beam (Operates only HI beam switch) • Rear washer switch • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 • Wiper intermittent dial position 3 | [Figure PKIB4958J] 1.2 V |

# [DI-80] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 35 | W/G | Combination switch output 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] 7.2 V |
| 35 | W/G | Combination switch output 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Lighting switch 2ND • Lighting switch PASSING (Operates only PASSING switch) • Front wiper switch INT • Front wiper switch HI | [Figure PKIB4958J] 1.2 V |
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] 7.2 V |

# [DI-80] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value (Approx.) |
|---|---|---|---|---|---|---|
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Turn signal switch to right • Turn signal switch to left • Front wiper switch MIST • Front wiper switch LO • Front washer switch | [Figure PKIB4958J] 1.2 V |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); 151050; 10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); 151050; 10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]

# [DI-80] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

[Figure PKIB4958J. Text in the figure: (V); 151050; 10ms.]

# [DI-81] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Signal name | Measuring condition |  | Reference value (Approx.) |
|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Reference value (Approx.) |
| 37 | B/R | Key switch signal | OFF | Key is removed. | 0 V |
| 37 | B/R | Key switch signal | OFF | Key is inserted. | 12 V |
| 38 | W/L | Ignition power supply | ON | — | Battery voltage |
| 39 | L | CAN-H | — | — | — |
| 40 | P | CAN-L | — | — | — |
| 42 | GY | Battery power supply (FUSE) | OFF | — | Battery voltage |
| 52 | B | Ground | ON | — | 0 V |
| 55 | R | Battery power supply (F/L) | OFF | — | Battery voltage |
| 62 | L | Driver side door switch signal | OFF | Door switch is released. (Door switch ON) | 0 V |

# [DI-81] WARNING CHIME › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  | Reference value (Approx.) |
|---|---|---|---|---|---|
| 62 | L | Driver side door switch signal | OFF | Door switch is pressed. (Door switch OFF) | 5 V |
