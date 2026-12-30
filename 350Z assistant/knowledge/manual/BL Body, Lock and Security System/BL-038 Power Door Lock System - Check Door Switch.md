# [BL-38 to BL-46] POWER DOOR LOCK SYSTEM — Check Door Switch — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-38 to BL-46 (BL.pdf pages 38–46), parts group 24814, Revision: 2006 November. Part 3 of 4 of the topic “POWER DOOR LOCK SYSTEM”.

In this file: Check Door Switch (BL-38); Check Key Switch (insert) (BL-40); Check Door Lock and Unlock Switch (BL-42); Check Driver Side Door Lock Actuator (BL-45); Check Passenger Side Door Lock Actuator (BL-46).

# [BL-38] POWER DOOR LOCK SYSTEM › Check Door Switch › 1. CHECK DOOR SWITCH INPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

**With CONSULT-III**
Check door switches (“DOOR SW-AS” and “DOOR SW-DR”) in “DATA MONITOR” mode with CONSULT-III.

| Monitor item | Condition |
|---|---|
| DOOR SW-DR | OPEN : ON |
| DOOR SW-DR | CLOSE : OFF |
| DOOR SW-AS | OPEN : ON |
| DOOR SW-AS | CLOSE : OFF |

  **Without CONSULT-III**
Check voltage between BCM connector and ground.
[Figure PIIA9539E. Text in the figure: CONNECT; H.S.; BCM connector.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-38] POWER DOOR LOCK SYSTEM › Check Door Switch › 1. CHECK DOOR SWITCH INPUT SIGNAL (continued) — 2007 350Z service manual, Body, Lock and Security System

| Item | Terminals |  |  | Condition of door switch | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| Item | Connector | (+) | (–) | Condition of door switch | Voltage (V) (Approx.) |
| Item | Connector | Terminal (Wire color) | (–) | Condition of door switch | Voltage (V) (Approx.) |
| Driver side door switch | B83 | 62 (L) | Ground | Open | 0 |
| Driver side door switch | B83 | 62 (L) | Ground | Close | 5 |
| Passenger side door switch | M90 | 12 (P) | Ground | Open | 0 |
| Passenger side door switch | M90 | 12 (P) | Ground | Close | 5 |

OK or NG
  OK    >> Door switch is OK.
  NG    >> GO TO 2.

# [BL-39] POWER DOOR LOCK SYSTEM › Check Door Switch › 2. CHECK DOOR SWITCH CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Disconnect door switch and BCM connector.
3. Check continuity between door switch harness connector B17, B23, terminals 1 and BCM harness connector B83 terminals 62 (driver side) or M90 terminal 12 (passenger side).
        **Driver side door**
[Figure PIIA9540E. Text in the figure: DISCONNECT; H.S.; Door switch; connector; BCM connector.]
        **1 (L) – 62 (L)    : Continuity should exist.**
        **Passenger door**
        **1 (P) – 12 (P)    : Continuity should exist.**
4. Check continuity between door switch harness connector B17, B23, terminals 1 and ground.
        **1 (L or P) – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace harness.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-39] POWER DOOR LOCK SYSTEM › Check Door Switch › 3. CHECK DOOR SWITCH — 2007 350Z service manual, Body, Lock and Security System

Check continuity between door switch harness connector B17 (driver side) or B23 (passenger side) terminal 1 and ground.
[Figure PIIA3351E. Text in the figure: DISCONNECT; T.S.; Door switch.]

| Terminal (Wire color) |  | Door switch | Continuity |
|---|---|---|---|
| 1 (L or P) | Ground | Pushed | No |
| 1 (L or P) | Ground | Released | Yes |

OK or NG
  OK    >> Further inspection is necessary. Refer to symptom
          chart.
  NG    >> Replace malfunction door switch.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-40] POWER DOOR LOCK SYSTEM › Check Key Switch (insert) › 1. CHECK KEY SWITCH INPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

**With CONSULT-III**
Check ignition key cylinder switch “KEY ON SW” in “DATE MONITOR” mode with CONSULT-II
• When key is inserted in ignition key cylinder
        **KEY ON SW    :ON**
• When key is removed in ignition key cylinder
        **KEY ON SW    :OFF**
  **Without CONSULT-III**
Check voltage between BCM connector and ground.
[Figure PIIA9541E. Text in the figure: CONNECT; H.S.; BCM connector.]

| Connector | Terminal (Wire color) |  | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|
| Connector | (+) | (-) | Condition | Voltage (V) (Approx.) |
| M90 | 37 (B/R) | Ground | Key is inserted | Battery voltage |
| M90 | 37 (B/R) | Ground | Key is removed | 0 |

OK or NG
  OK    >> Key switch is OK.
  NG    >> GO TO 2.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-40] POWER DOOR LOCK SYSTEM › Check Key Switch (insert) › 2. CHECK KEY SWITCH (INSERT) — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Disconnect key switch connector.
3. Check continuity between key switch terminals 1 and 2.
[Figure PIIA2627E. Text in the figure: DISCONNECT; T.S.; Key switch.]

| Connector | Terminals |  | Condition | Continuity |
|---|---|---|---|---|
| M25 | 1 | 2 | Key is inserted in ignition key cylinder | Yes |
| M25 | 1 | 2 | Key is removed from ignition key cylinder | No |

OK or NG
  OK    >> GO TO 3.
  NG    >> Replace key switch.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-41] POWER DOOR LOCK SYSTEM › Check Key Switch (insert) › 3. CHECK KEY SWITCH CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Disconnect BCM connector.
2. Check continuity between BCM harness connector M90 terminal 37 and key switch harness connector M25 terminal 1.
[Figure PIIB1258E. Text in the figure: DISCONNECT; H.S.; Key switch; BCM connector; connector.]
        **37 (B/R) - 1 (B/R)    : Continuity should exist.**
3. Check continuity between BCM harness connector M90 terminal 37 and ground.
        **37 (B/R) - Ground    : Continuity should not exist.**
OK or NG
  OK    >> Check the following.
          • 10A fuse [No.21, located in the fuse block (J/B)]
          • Harness for open or short between key switch and fuse
  NG    >> Repair harness or connector.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-42] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 1. CHECK POWER WINDOW OPERATION — 2007 350Z service manual, Body, Lock and Security System

Does power window system operate normally? YES or NO?
  YES    >> GO TO 2
  NO    >> Refer to GW-30, "Trouble Diagnoses Symptom Chart" .

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-42] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 2. CHECK DOOR LOCK AND UNLOCK SWITCH OUTPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

**With CONSULT-III**
Check door lock and unlock switch (“LOCK SW DR/AS”, “UNLK SW DR/AS”) in DATA MONITOR mode with CONSULT-II. Refer to BL-35, "DATA MONITOR" .
• When door lock and unlock switch is turned to LOCK
        **CDL LOCK SW    :ON**
• When door lock and unlock switch is turned to UNLOCK
        **CDL UNLOCK SW    :ON**
  **Without CONSULT-III**
1. Remove key from ignition switch, and close the doors of driver side and passenger side.
2. Check the signal between BCM connector and ground with oscilloscope when door lock and unlock switch (driver side and passenger side) is turned “LOCK” or “UNLOCK”.
3. Make sure signals which are shown in the figure below can be detected during 10 second just after door lock and unlock switch (driver side or passenger side) is turned “LOCK” or “UNLOCK”.
[Figure PIIA6379E. Text in the figure: CONNECT; H.S.; BCM connector.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-42] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 2. CHECK DOOR LOCK AND UNLOCK SWITCH OUTPUT SIGNAL (continued) — 2007 350Z service manual, Body, Lock and Security System

| Connector | Terminal (Wire color) |  | Signal (Reference value) |
|---|---|---|---|
| Connector | (+) | (–) | Signal (Reference value) |
| M90 | 22 (Y) | Ground | [Figure PIIA1297E] |

[Figure PIIA1297E. Text in the figure: (V); 10 ms.]
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 4.

# [BL-42] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 3. CHECK BCM OUTPUT SIGNAL — 2007 350Z service manual, Body, Lock and Security System

Check power window serial link (“POWER WINDOW DOWN”) in “ACTIVE TEST” mode with CONSULT-III. Refer to BL-74, "Active Test" . When “ACTIVE TEST” is executed, the window of driver side and passenger side are go down. OK or NG
  OK    >> Further inspection is necessary. Refer to symptom chart.
  NG    >> Replace BCM.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-43] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 4. CHECK DOOR LOCK AND UNLOCK SWITCH GROUND CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Disconnect power window main switch (door lock and unlock switch) and power window sub-switch (door lock and unlock switch) connector.
3. Check continuity between power window main switch (door lock and unlock switch) harness connector D7 terminal 15 and ground.
        **15 (B) – Ground    : Continuity should exist.**
[Figure PIIA2358E. Text in the figure: DISCONNECT; H.S.; Power window main; switch connector.]
4. Check continuity between power window sub-switch (door lock and unlock switch) harness connector D37 terminal 11 and ground.
        **11 (B) – Ground    : Continuity should exist.**
[Figure PIIA2359E. Text in the figure: DISCONNECT; H.S.; Power window; sub-switch connector.]
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair or replace harness.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-44] POWER DOOR LOCK SYSTEM › Check Door Lock and Unlock Switch › 5. CHECK POWER WINDOW SERIAL LINK CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Disconnect BCM connector.
2. Check continuity between BCM harness connector M90 terminal 22 and power window main switch (door lock and unlock switch) harness connector D7 terminal 12.
[Figure PIIA9542E. Text in the figure: DISCONNECT; H.S.; BCM connector; Power window; main switch; connector.]
        **22 (Y) – 12 (PU/W)    : Continuity should exist.**
3. Check continuity between BCM harness connector M90 terminal 22 and power window sub-switch (door lock and unlock switch) harness connector D37 terminal 16.
        **22 (Y) – 16 (SB)    : Continuity should exist.**
[Figure PIIA9543E. Text in the figure: DISCONNECT; H.S.; BCM connector; Power window; sub-switch; connector.]
OK or NG
  OK    >> Replace power window main switch.
  NG    >> Repair or replace harness.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-45] POWER DOOR LOCK SYSTEM › Check Driver Side Door Lock Actuator › 1. CHECK DOOR LOCK ACTUATOR SIGNAL — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Check voltage between BCM connector and ground.
[Figure PIIA6383E. Text in the figure: CONNECT; H.S.; BCM connector; 44,50.]

| Connector | Terminal (Wire color) |  | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|
| Connector | (+) | (–) | Condition | Voltage (V) (Approx.) |
| M91 | 44 (Y) | Ground | Driver door lock/unlock switch is turned to UNLOCK. | Battery 0 → → 0 voltage |
| M91 | 50 (PU) | Ground | Driver door lock/unlock switch is turned to LOCK. | Battery 0 → → 0 voltage |

OK or NG
  OK    >> GO TO 2.
  NG    >> Replace BCM.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-45] POWER DOOR LOCK SYSTEM › Check Driver Side Door Lock Actuator › 2. CHECK DOOR LOCK ACTUATOR CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Disconnect BCM connector.
2. Check continuity between BCM harness connector M91 terminals 44, 50 and driver side door lock actuator harness connector D11 terminals 1, 3.
[Figure PIIB1261E. Text in the figure: DISCONNECT; H.S.; T.S.; Driver side door lock; BCM connector; actuator connector; 44,50; 1.3.]
        **44 (Y) – 3 (Y)    : Continuity should exist.**
        **50 (PU) – 1 (PU)    : Continuity should exist.**
3. Check continuity between BCM harness connector M91 terminals 44, 50 and ground.
        **44 (Y) – Ground    : Continuity should not exist.**
        **50 (PU) – Ground    : Continuity should not exist.**
OK or NG
  OK    >> Replace driver side door lock actuator.
  NG    >> Repair or replace harness between BCM and driver side
          door lock actuator.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-46] POWER DOOR LOCK SYSTEM › Check Passenger Side Door Lock Actuator › 1. CHECK DOOR LOCK ACTUATOR SIGNAL — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Check voltage between passenger side door lock actuator connector and ground.
[Figure PIIA6385E. Text in the figure: CONNECT; H.S.; BCM connector; 50,51.]

| Connector | Terminal (Wire color) |  | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|
| Connector | (+) | (–) | Condition | Voltage (V) (Approx.) |
| M91 | 50 (PU) | Ground | Door lock/unlock switch is turned to LOCK. | Battery 0 → → 0 voltage |
| M91 | 51 (W/R) | Ground | Door lock/unlock switch is turned to UNLOCK. | Battery 0 → → 0 voltage |

OK or NG
  OK    >> GO TO 2.
  NG    >> Replace BCM.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-46] POWER DOOR LOCK SYSTEM › Check Passenger Side Door Lock Actuator › 2. CHECK DOOR LOCK ACTUATOR CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Disconnect BCM connector.
2. Check continuity between BCM harness connector M91 terminals 50, 51 and passenger side door lock actuator harness connector D40 terminals 1, 3.
[Figure PIIB3790E. Text in the figure: H.S.; T.S.; Passenger side; door lock actuator connector; BCM connector; 1.3; 50,51.]
        **50 (PU) – 1 (PU)    : Continuity should exist.**
        **51 (W/R) – 3 (GY)    : Continuity should exist.**
3. Check continuity between BCM harness connector M91 terminals 50, 51 and ground.
        **50 (PU) – Ground    : Continuity should not exist.**
        **51 (W/R) – Ground    : Continuity should not exist.**
OK or NG
  OK    >> Replace passenger side door lock actuator.
  NG    >> Repair or replace harness between BCM and passenger side door lock actuator.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.
