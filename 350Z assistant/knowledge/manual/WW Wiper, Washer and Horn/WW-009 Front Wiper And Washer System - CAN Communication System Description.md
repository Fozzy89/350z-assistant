# [WW-9 to WW-17] FRONT WIPER AND WASHER SYSTEM — CAN Communication System Description — 2007 350Z service manual, Wiper, Washer and Horn — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WW (Wiper, Washer and Horn), WW-9 to WW-17 (WW.pdf pages 9–17), parts group 28810, Revision: 2006 November. Part 2 of 5 of the topic “FRONT WIPER AND WASHER SYSTEM”.

In this file: CAN Communication System Description (WW-9); CAN Communication Unit (WW-9); Schematic (WW-10); Wiring Diagram — WIPER — (WW-11); Terminals and Reference Values for BCM (WW-14); Terminals and Reference Values for IPDM E/R (WW-17).

# [WW-9] FRONT WIPER AND WASHER SYSTEM › CAN Communication System Description — 2007 350Z service manual, Wiper, Washer and Horn

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-9] FRONT WIPER AND WASHER SYSTEM › CAN Communication Unit — 2007 350Z service manual, Wiper, Washer and Horn

Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-10] FRONT WIPER AND WASHER SYSTEM › Schematic — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT4003E. Text read from the wiring diagram (labels only, connections are in the drawing): 12; (Intelligent power distribution module engine room).; 2 3 4 5 6 7 10 9 8; FRONT; WASHER; COMBINATION SWITCH; FUSE; PUMP; 36 35 34 33 32 6; * : This relay is built into the IPDM E/R; 38; 42; FUSIBLE; LINK; BCM (BODY CONTROL MODULE); WIPER; MOTOR; 52; HIGH; RELAY; LOW; STOP; ENT POWER DISTRIBUTION; 40; 39; ENGINE ROOM); CONNECTOR; BATTERY; DATA LINK; DATA LINE; E/R; JG; IPDM; NOI; IGNITION SWITCH; ON or START; To CAN system.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-11] FRONT WIPER AND WASHER SYSTEM › Wiring Diagram — WIPER — — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5737E. Text read from the wiring diagram (labels only, connections are in the drawing): WW-WIPER-01; IGNITION SWITCH; BATTERY; ON OR START; 30A; IGNITION; 15A; 73; RELAY; 78; IPDM E/R; (INTELLIGENT; FRONT; POWER; REFER TO; PG-POWER.; WIPER; DISTRIBUTION; HIGH; MODULE; ENGINE ROOM); E8; F/WIP F/WIP; +IG; +B; E9; HI RLY RLY; CPU; AUTO; GND; STOP; (POWER); (SIGNAL); 21; 31; 32; 38; 60; L/B; L/Y; NT; : WITH VDC SYSTEM, NAVIGATION SYSTEM; OR TELEPHONE; LOW; : WITHOUT VDC SYSTEM, NAVIGATION;

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-11] FRONT WIPER AND WASHER SYSTEM › Wiring Diagram — WIPER — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5737E, text continued: SYSTEM AND TELEPHONE; MOVE; MOTOR; 52; E12; F3; F103; F151; B113; E43; E17; F152; B102; 23; 22; 20; 19; 18; 17; E7; 37; 36; 35; 34; 33; 51; 50; 49; 48; 47; 46; 45; E52; 30; 29; 28; 27; 26; 25; 24; GY; 44; 43; 42; 41;
[Wiring diagram TKWT5737E, text continued: 40; 39; 59; 58; 57; 56; 55; 54; 53; H.S..]

# [WW-12] FRONT WIPER AND WASHER SYSTEM › Wiring Diagram — WIPER — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5738E. Text read from the wiring diagram (labels only, connections are in the drawing): WW-WIPER-02; :DATA LINE; IGNITION SWITCH; BATTERY; ON OR START; FUSE; 10A; 40A; BLOCK; 71; 84; 18; (J/B); M4; IPDM E/R; 1A; 15A; REFER TO; PG-POWER.; (INTELLIGENT; POWER; DISTRIBUTION; GY; MODULE; +B; ENGINE ROOM); E8; E9; CPU; CAN-H; CAN-L; 48; 49; 44; OR; E108; 71G; ■ G; TO EC-MAIN; M15; FRONT WASHER; W/L; PUMP; 55; 42;

# [WW-12] FRONT WIPER AND WASHER SYSTEM › Wiring Diagram — WIPER — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT5738E, text continued: 38; 29; BAT; IGN; BCM; (F/L); (FUSE); (BODY; CONTROL; MODULE); M90; M91; 5G; NEXT PAGE; 7G; 2G; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 37; 36; 35; 34; 33; 52; 51; 50; 47; 46; 45; E29; 43; 41; 40; 39; 60; 59; 58; 57; 56; 54; 53; H.S.; -FUSE BLOCK-JUNCTION; BOX (J/B);
[Wiring diagram TKWT5738E, text continued: -ELECTRICAL; UNITS.]

# [WW-13] FRONT WIPER AND WASHER SYSTEM › Wiring Diagram — WIPER — (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Wiring diagram TKWT4006E. Text read from the wiring diagram (labels only, connections are in the drawing): WW-WIPER-03; :DATA LINE; PRECEDING; PAGE; 11; IGN; (FR WASHER; COMBINATION; PUMP); SWITCH; OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT; INPUT; M29; GND; 10; 12; W/R; W/G; W/L; G/B; Y/G; Y/R; PU/W; L/W; GY; LW; 36; 35; 34; 33; 32; COMBI; BCM; SW; (BODY; CONTROL; MODULE); CAN-L; M90; M91; CAN-H; 39; 40; 52; TO LAN-CAN;
[Wiring diagram TKWT4006E, text continued: 14; DATA LINK; CONNECTOR; M8; M30; M66; REFER TO THE FOLLOWING.; 16151413; 1110; 13; -ELECTRICAL; 8|7; 21; UNITS.]

# [WW-14] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM — 2007 350Z service manual, Wiper, Washer and Horn

**CAUTION:**
• Check combination switch system terminal waveform under the loaded condition with lighting switch, turn signal switch and wiper switch OFF not to be fluctuated by overloaded.
• Turn wiper dial position to 4 except when checking waveform or voltage of wiper dial position. Wiper dial position can be confirmed on CONSULT-III. Refer to WW-19, "DATA MONITOR" .

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 4 | PU/W | Combination switch input 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | Approx. 0 V |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-14] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 4 | PU/W | Combination switch input 3 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Front wiper switch MIST • Front wiper switch INT • Front wiper switch LO | [Figure PKIB4959J] Approx. 1.0 V |
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | Approx. 0 V |

# [WW-14] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 5 | Y/R | Combination switch input 2 | ON | Lighting, turn, wiper switch | Any of the conditions below • Front washer switch • Wiper intermittent dial position 1 • Wiper intermittent dial position 5 • Wiper intermittent dial position 6 | [Figure PKIB4959J] Approx. 1.0 V |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]
[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]

# [WW-15] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | Approx. 0 V |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Front wiper switch HI • Wiper intermittent dial position 3 | [Figure PKIB4959J] Approx. 1.0 V |
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 | [Figure PKIB4952J] Approx. 1.7 V |

# [WW-15] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 6 | Y/G | Combination switch input 1 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 6 • Wiper intermittent dial position 7 | [Figure PKIB4955J] Approx. 0.8 V |
| 32 | G/B | Combination switch output 5 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] Approx. 7.2 V |
| 32 | G/B | Combination switch output 5 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 • Wiper intermittent dial position 6 • Wiper intermittent dial position 7 | [Figure PKIB4956J] Approx. 1.0 V |

[Figure PKIB4959J. Text in the figure: (V); 51050; 10ms.]

# [WW-15] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIB4952J. Text in the figure: (V); 151050; +10ms.]
[Figure PKIB4955J. Text in the figure: (V); 1050; 10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4956J. Text in the figure: (V); 10ms.]

# [WW-16] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] Approx. 7.2 V |
| 33 | G | Combination switch output 4 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 5 • Wiper intermittent dial position 6 | [Figure PKIB4958J] Approx. 1.2 V |
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch | OFF (Wiper intermittent dial position 4) | [Figure PKIB4960J] Approx. 7.2 V |

# [WW-16] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 34 | W/L | Combination switch output 3 | ON | Lighting, turn, wiper switch | Any of the conditions below • Wiper intermittent dial position 1 • Wiper intermittent dial position 2 • Wiper intermittent dial position 3 | [Figure PKIB4958J] Approx. 1.2 V |
| 35 | W/G | Combination switch output 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] Approx. 7.2 V |
| 35 | W/G | Combination switch output 2 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Front wiper switch INT • Front wiper switch HI | [Figure PKIB4958J] Approx. 1.2 V |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]

# [WW-16] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIB4958J. Text in the figure: (V); +10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); +10ms.]
[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); +10ms.]

# [WW-17] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | OFF | [Figure PKIB4960J] Approx. 7.2 V |
| 36 | W/R | Combination switch output 1 | ON | Lighting, turn, wiper switch (Wiper intermittent dial position 4) | Any of the conditions below • Front wiper switch MIST • Front wiper switch LO • Front washer switch | [Figure PKIB4958J] Approx. 1.2 V |
| 38 | W/L | Ignition switch (ON) | ON | — |  | Battery voltage |
| 39 | L | CAN − H | — | — |  | — |
| 40 | P | CAN − L | — | — |  | — |

# [WW-17] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for BCM (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 42 | GY | Battery power supply | OFF | — |  | Battery voltage |
| 52 | B | Ground | ON | — |  | Approx. 0 V |
| 55 | R | Battery power supply | OFF | — |  | Battery voltage |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
[Figure PKIB4958J. Text in the figure: (V); +10ms.]

# [WW-17] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for IPDM E/R — 2007 350Z service manual, Wiper, Washer and Horn

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| Terminal No. | Wire color | Signal name | Ignition switch | Operation or condition | Operation or condition | Reference value |
| 21 | L | Low speed signal | ON | Wiper switch | OFF | Approx. 0 V |
| 21 | L | Low speed signal | ON | Wiper switch | LOW | Battery voltage |
| 31 | L/B | High speed signal | ON | Wiper switch | OFF | Approx. 0 V |
| 31 | L/B | High speed signal | ON | Wiper switch | HI | Battery voltage |
| 32 | L/Y | Wiper auto stop signal | ON | Wiper operating |  | Battery voltage |
| 32 | L/Y | Wiper auto stop signal | ON | Wiper stopped |  | Approx. 0 V |
| 38 | B | Ground | ON | — |  | Approx. 0 V |
| 44 | OR | Washer pump power supply | ON | — |  | Battery voltage |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-17] FRONT WIPER AND WASHER SYSTEM › Terminals and Reference Values for IPDM E/R (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Terminal No. | Wire color | Signal name | Measuring condition |  |  | Reference value |
|---|---|---|---|---|---|---|
| 48 | L | CAN − H | — | — |  | — |
| 49 | P | CAN − L | — | — |  | — |
| 60 | B | Ground | ON | — |  | Approx. 0 V |
