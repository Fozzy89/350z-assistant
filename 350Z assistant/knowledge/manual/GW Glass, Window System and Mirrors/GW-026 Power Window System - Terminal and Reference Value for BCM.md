# [GW-26 to GW-31] POWER WINDOW SYSTEM — Terminal and Reference Value for BCM — 2007 350Z service manual, Glass, Window System and Mirrors — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section GW (Glass, Window System and Mirrors), GW-26 to GW-31 (GW.pdf pages 26–31), parts group 25401, Revision: 2006 November. Part 2 of 5 of the topic “POWER WINDOW SYSTEM”.

In this file: Terminal and Reference Value for BCM (GW-26); Terminal and Reference Value for Power Window Main Switch (GW-27); Terminal and Reference Value for Power Window Sub-Switch (GW-28); CONSULT-III Function (BCM) (GW-29); Work Flow (GW-30); Trouble Diagnoses Symptom Chart (GW-30).

# [GW-26] POWER WINDOW SYSTEM › Terminal and Reference Value for BCM — 2007 350Z service manual, Glass, Window System and Mirrors

| Terminal | Wire color | Item | Signal input/output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 11 | LG | Ignition switch ACC power supply (ACC or ON) | Input | Ignition switch (ACC or ON position) | Battery voltage |
| 12 | P | Passenger side door switch | Input | ON (open) | 0 |
| 12 | P | Passenger side door switch | Input | OFF (closed) | Battery voltage |
| 22 | Y | Power window serial link | Input/Output | — | [Figure PIIA2344J] |
| 38 | W/L | Ignition switch ON power supply (ON or START) | Input | Ignition switch (ON or START position) | Battery voltage |
| 39 | L | CAN-H | Input/Output | — | — |
| 40 | P | CAN-L | Input/Output | — | — |
| 42 | GY | Power source (Fuse) | Input | — | Battery voltage |
| 52 | B | Ground | — | — | 0 |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-26] POWER WINDOW SYSTEM › Terminal and Reference Value for BCM (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Terminal | Wire color | Item | Signal input/output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 53 | Y/B | Rap signal | Output | IGN SW ON | Battery voltage |
| 53 | Y/B | Rap signal | Output | Within 45 second after ignition switch is turned to OFF | Battery voltage |
| 53 | Y/B | Rap signal | Output | When driver side or passenger side door is open in power window timer operates | 0 |
| 54 | W | Power window switch power supply | Output | — | Battery voltage |
| 55 | R | Power source (Fusible link) | Input | — | Battery voltage |
| 62 | L | Driver side door switch | Input | ON (open) | 0 |
| 62 | L | Driver side door switch | Input | OFF (closed) | Battery voltage |

[Figure PIIA2344J. Text in the figure: (M); 200 ms.]

# [GW-27] POWER WINDOW SYSTEM › Terminal and Reference Value for Power Window Main Switch — 2007 350Z service manual, Glass, Window System and Mirrors

| Terminal | Wire Color | Item | Signal input/output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 1 | W | BAT power supply | Input | — | Battery voltage |
| 4* | P | Power window down request signal | Input | When soft top open/close function starts and window down function is operating. | 0 |
| 4* | P | Power window down request signal | Input | Other than above | 5 |
| 5 | OR | Encoder power supply | Input | — | 10 |
| 6 | B/R | Key cylinder lock switch | Output | Key position (Neutral → Locked) | 5 → 0 |
| 7 | SB | Key cylinder unlock switch | Output | Key position (Neutral → Unlocked) | 5 → 0 |
| 8 | L | Driver side power window motor UP signal | Output | When power window motor UP operation. | Battery voltage |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-27] POWER WINDOW SYSTEM › Terminal and Reference Value for Power Window Main Switch (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Terminal | Wire Color | Item | Signal input/output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 9 | Y | Limit switch signal | Input | Driver side door window is between fully-open and just before fully-closed position (ON). | 0 |
| 9 | Y | Limit switch signal | Input | Driver side door window is between just before fully-closed position and fully-closed position (OFF). | 5 |
| 10 | BR | Rap signal | Output | IGN SW ON | Battery voltage |
| 10 | BR | Rap signal | Output | Within 45 second after ignition switch is turned to OFF | Battery voltage |
| 10 | BR | Rap signal | Output | When driver side or passenger side door is open in power window timer is operates | 0 |
| 11 | G | Driver side power window motor DOWN signal | Output | When power window motor DOWN operation. | Battery voltage |

# [GW-27] POWER WINDOW SYSTEM › Terminal and Reference Value for Power Window Main Switch (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Terminal | Wire Color | Item | Signal input/output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 12 | PU/W | Power window serial link | Input/Output | — | [Figure PIIA2344J] |
| 13 | GY | Encoder pulse signal | Input/Output | When power window motor operates. | [Figure OCC3383D] |
| 14 | LG | Limit switch and encoder ground | — | — | 0 |
| 15 | B | Ground | — | — | 0 |

[Figure PIIA2344J. Text in the figure: (M); 200 ms.]
[Figure OCC3383D. Text in the figure: (V); 6420; 10mS.]
*: For Roadster

# [GW-28] POWER WINDOW SYSTEM › Terminal and Reference Value for Power Window Sub-Switch — 2007 350Z service manual, Glass, Window System and Mirrors

| Terminal | Wire Color | Item | Signal input/output | Condition | Voltage (V) (Approx) |
|---|---|---|---|---|---|
| 3 | GY | Limit switch and encoder ground | — | — | 0 |
| 4 | R | Encoder power supply | Input | — | 10 |
| 8 | L | Passenger side power window motor UP signal | Output | When power window motor UP operation. | Battery voltage |
| 9 | G | Passenger side power window motor DOWN signal | Output | When power window motor DOWN operation. | Battery voltage |
| 10 | W | BAT power supply | Input | — | Battery voltage |
| 11 | B | Ground | — | — | 0 |
| 12 | PU | Encoder pulse signal | Input/Output | When power window motor operates. | [Figure OCC3383D] |
| 13* | P | Power window down request signal | Input | When soft top open/close function starts and window down function is operating. | 0 |
| 13* | P | Power window down request signal | Input | Except the above | 5 |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-28] POWER WINDOW SYSTEM › Terminal and Reference Value for Power Window Sub-Switch (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Terminal | Wire Color | Item | Signal input/output | Condition | Voltage (V) (Approx) |
|---|---|---|---|---|---|
| 15 | BR | Limit switch signal | Input | Passenger side door window is between fully-open and just before fully-closed position (ON). | 0 |
| 15 | BR | Limit switch signal | Input | Passenger side door window is between just before fully-closed position and fully-closed position (OFF). | 5 |
| 16 | SB | Power window serial link | Input/Output | — | [Figure PIIA2344J] |

[Figure OCC3383D. Text in the figure: (V); 6420; 10mS.]
[Figure PIIA2344J. Text in the figure: (M); 200 ms.]
*: For Roadster

# [GW-29] POWER WINDOW SYSTEM › CONSULT-III Function (BCM) — 2007 350Z service manual, Glass, Window System and Mirrors

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| BCM diagnostic test item | Check item diagnostic test mode | Content |
|---|---|---|
| RETAINED PWR | Work support | Changes setting of each function. |
| RETAINED PWR | Data monitor | Displays the input data of BCM in real time. |
| RETAINED PWR | Active test | Gives a drive signal to a load to check the operation. |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-29] POWER WINDOW SYSTEM › CONSULT-III Function (BCM) › WORK SUPPORT — 2007 350Z service manual, Glass, Window System and Mirrors

| Work item | Description |
|---|---|
| RETAINED PWR | Rap signal’s power supply period can be changed by mode setting. Selects rap signal’s power supply period between three steps • MODE 1 (45 sec.) / MODE 2 (OFF) / MODE 3 (2 min.). |

**DATE MONITOR**

| Monitor item | Description |
|---|---|
| IGN ON SW | Indicates [ON/OFF] condition of ignition switch. |
| DOOR SW–DR | Indicates [ON/OFF] condition of driver side door switch. |
| DOOR SW–AS | Indicates [ON/OFF] condition of passenger side door switch. |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-29] POWER WINDOW SYSTEM › CONSULT-III Function (BCM) › ACTIVE TEST — 2007 350Z service manual, Glass, Window System and Mirrors

| Test item | Description |
|---|---|
| RETAINED PWR | This test is able to supply RAP signal (power) from BCM (body control module) to power window system and power sunroof system (if equipped). Those systems can be operated when turning on “RETAINED PWR” on CONSULT-III screen even if the ignition switch is turned OFF. NOTE: During this test, CONSULT-III can be operated with ignition switch in “OFF” position. “RETAINED PWR” should be turned “ON” or “OFF” on CONSULT-III screen when ignition switch is ON. Then turn ignition switch OFF to check retained power operation. CONSULT-III might be stuck if “RETAINED PWR” is turned to “ON” or “OFF” on CONSULT-III screen when ignition switch is OFF position. |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-30] POWER WINDOW SYSTEM › Work Flow — 2007 350Z service manual, Glass, Window System and Mirrors

1. Check the symptom and customer's requests.
2. Understand the outline of system. Refer to GW-19, "System Description" .
3. According to the trouble diagnosis chart, repair or replace the cause of the malfunction. Refer to GW-30, "Trouble Diagnoses Symptom Chart" .
4. Does power window system operate normally? If Yes, GO TO 5, If No, GO TO 3.
5. INSPECTION END

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-30] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart — 2007 350Z service manual, Glass, Window System and Mirrors

• Make sure that other systems using the signal of the following check systems operate normally.

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| None of the power windows can be operated using any switch. | 1. Check BCM power supply and ground circuit | GW-32 |
| None of the power windows can be operated using any switch. | 2. Check power window main switch power supply and ground circuit | GW-46 |
| None of the power windows can be operated using any switch. | 3. Check power window serial link | GW-44 |
| None of the power windows can be operated using any switch. | 4. Replace BCM. | BCS-17 |
| Driver side power window cannot be operated | 1.Check driver side power window motor circuit | GW-33 |
| Driver side power window cannot be operated | 2. Replace the power window main switch. | GW-46 |
| Passenger side power window cannot be operated. | 1. Check power window sub-switch power supply and ground circuit | GW-47 |

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-30] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| Passenger side power window cannot be operated. | 2. Check power window serial link | GW-44 |
| Passenger side power window cannot be operated. | 3. Check passenger side power window motor circuit | GW-33 |
| Passenger side power window cannot be operated. | 4. Replace BCM. | BCS-17 |
| Anti-pinch system does not operate normally (driver side). | 1. Door window sliding part malfunction • A foreign material adheres to window glass or grass run rubber. • Glass run rubber wear or deformation. • Sash is tilted too much, or not enough. | — |
| Anti-pinch system does not operate normally (driver side). | 2. Limit switch adjusting | GW-52 |
| Anti-pinch system does not operate normally (driver side). | 3. Check limit switch circuit (driver side) | GW-34 |

# [GW-30] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| Anti-pinch system does not operate normally (driver side). | 4. Check encoder circuit (driver side) | GW-37 |
| Anti-pinch system does not operate normally (passenger side). | 1. Door window sliding part malfunction • A foreign material adheres to window glass or grass run rubber. • Glass run rubber wear or deformation. • Sash is tilted too much, or not enough. | — |
| Anti-pinch system does not operate normally (passenger side). | 2. Limit switch adjusting | GW-52 |
| Anti-pinch system does not operate normally (passenger side). | 3. Check limit switch circuit (passenger side) | GW-36 |
| Anti-pinch system does not operate normally (passenger side). | 4. Check encoder circuit (passenger side) | GW-39 |

# [GW-30] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| Power window retained power operation does not operate properly. | 1. Check the retained power operation mode setting. | GW-29 |
| Power window retained power operation does not operate properly. | 2. Check door switch | GW-42 |
| Power window retained power operation does not operate properly. | 3. Replace BCM. | BCS-17 |

# [GW-31] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| Automatic window adjusting function does not operate. | 1. Check door switch | GW-42 |
| Automatic window adjusting function does not operate. | 2. Limit switch adjusting | GW-52 |
| Automatic window adjusting function does not operate. | 3. Check limit switch circuit (driver side) | GW-34 |
| Automatic window adjusting function does not operate. | 4. Check limit switch circuit (passenger side) | GW-36 |
| Automatic window adjusting function does not operate. | 5. Check power window serial link | GW-44 |
| Automatic window adjusting function does not operate. | 6. Replace BCM. | BCS-17 |
| Does not operate by the key cylinder switch. | 1. Check door key cylinder switch | GW-48 |
| Does not operate by the key cylinder switch. | 2. Replace the power window main switch. | EI-33 |
| Power window lock switch does not function. | 1. Check power window serial link | GW-44 |

# [GW-31] POWER WINDOW SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

(table continued)

| Symptom | Diagnoses / service procedure | Reference page |
|---|---|---|
| Power window lock switch does not function. | 2. Replace the power window main switch. | EI-33 |
| Auto operation does not operate but manual operate normally (driver side) | 1. Check encoder circuit (driver side) | GW-37 |
| Auto operation does not operate but manual operate normally (driver side) | 2. Replace power window main switch | EI-33 |
| Auto operation does not operate but manual operate normally (passenger side) | 1. Check encoder circuit (passenger side) | GW-39 |
| Auto operation does not operate but manual operate normally (passenger side) | 2. Replace power window sub-switch | EI-33 |
