# [BL-34] POWER DOOR LOCK SYSTEM › Terminals and Reference Value for BCM — 2007 350Z service manual, Body, Lock and Security System

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 12 | P | Passenger side door switch | Input | ON (Open) → OFF (Closed) | 0 → 5 |
| 22 | Y | Power window switch serial link | Input/ Output | — | [Figure PIIA2344J] |
| 30 | P | Back door opener switch | Input | Press the back door opener switch when driver side door is unlocked | 5 → 0 |
| 37 | B/R | Ignition key switch (insert) | Input | ON (Key inserted) → OFF (Key removed from IGN key cylinder) | Battery voltage → 0 |
| 39 | L | CAN-H | Input/ Output | — | — |
| 40 | P | CAN-L | Input/ Output | — | — |
| 42 | GY | Power source (Fuse) | Input | — | Battery voltage |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-34] POWER DOOR LOCK SYSTEM › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 44 | Y | Driver side door lock actuator (unlock) | Output | Door lock / unlock switch (Free → Unlock) | 0 → Battery voltage → 0 |
| 50 | PU | All door lock actuator (lock) | Output | Door lock / unlock switch (Free → Lock) | 0 → Battery voltage → 0 |
| 51 | W/R | Passenger side door lock actuator (unlock) | Output | Door lock / unlock switch (Free → Unlock) | 0 → Battery voltage → 0 |
| 52 | B | Ground | — | — | 0 |
| 55 | R | Power source (Fusible link) | Input | — | Battery voltage |
| 58 | R/W | Back door switch | Input | ON (Open) → OFF (Closed) | 0 → Battery voltage * |
| 62 | L | Driver side door switch | Input | ON (Open) → OFF (Closed) | 0 → 5 |

# [BL-34] POWER DOOR LOCK SYSTEM › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 68 | L/R | Back door opener output | Output | Press the back door opener switch when driver side door is unlocked | 0 → Battery voltage |

[Figure PIIA2344J. Text in the figure: (V); 200 ms.]
*When interior lamp battery saver control is in OFF: Approx. 5V

# [BL-34] POWER DOOR LOCK SYSTEM › Terminal and Reference Value for Power Window Main Switch — 2007 350Z service manual, Body, Lock and Security System

| Terminal | Wire color | Item | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|
| 6 | B/R | Key cylinder switch lock signal | Key position (Neutral → Locked) | 5 → 0 |
| 7 | SB | Key cylinder switch unlock signal | Key position (Neutral → Unlocked) | 5 → 0 |
| 12 | PU/W | Power window switch serial link | — | [Figure PIIA2344J] |
| 15 | B | Ground | — | 0 |

[Figure PIIA2344J. Text in the figure: (V); 200 ms.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-35] POWER DOOR LOCK SYSTEM › Work Flow — 2007 350Z service manual, Body, Lock and Security System

1. Check the symptom and customer's requests.
2. Understand the outline of system. Refer to BL-23, "System Description" .
3. Does power door lock system operate normally? If Yes, GO TO 6, If No, GO TO 4.
4. INSPECTION END.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-35] POWER DOOR LOCK SYSTEM › CONSULT-III Function (BCM) — 2007 350Z service manual, Body, Lock and Security System

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| BCM diagnosis part | Inspection item, self-diagnosis mode | Content |
|---|---|---|
| Door lock | Work support | Changes the setting for each function. |
| Door lock | Data monitor | Displays BCM input data on real-time basis. |
| Door lock | Active test | Sends drive signals to door lock actuator to perform operation check. |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-35] POWER DOOR LOCK SYSTEM › CONSULT-III Function (BCM) › WORK SUPPORT — 2007 350Z service manual, Body, Lock and Security System

| Work item | Description |
|---|---|
| DOOR LOCK-UNLOCK SET | Select unlock mode can be changed in this mode. Selects ON-OFF of select unlock mode. |
| ANTI-LOCK OUT SET | Key reminder door mode can be changed in this mode. Selects ON-OFF of key reminder door mode. |

**DATA MONITOR**

| Monitor item “operation” |  | Content |
|---|---|---|
| KEY ON SW | “ON/OFF” | Indicates [ON/OFF] condition of key switch. |
| LOCK SW DR/AS | “ON/OFF” | Indicates [ON/OFF] condition of lock signal from lock/unlock switch of driver and passenger side. |
| UNLK SW DR/AS | “ON/OFF” | Indicates [ON/OFF] condition of unlock signal from lock/unlock switch of driver and passenger side. |
| KEY CYL LK-SW | “ON/OFF” | Indicates [ON/OFF] condition of lock signal from key cylinder. |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-35] POWER DOOR LOCK SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Monitor item “operation” |  | Content |
|---|---|---|
| KEY CYL UN-SW | “ON/OFF” | Indicates [ON/OFF] condition of unlock signal from key cylinder. |
| LK BUTTON/SIG | “ON/OFF” | Indicates [ON/OFF] condition of lock signal from key fob. |
| UN BUTTON/SIG | “ON/OFF” | Indicates [ON/OFF] condition of unlock signal from key fob. |
| IGN ON SW | “ON/OFF” | Indicates [ON/OFF] condition of ignition switch. |
| DOOR SW-DR | “ON/OFF” | Indicates [ON/OFF] condition of driver side door switch. |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-35] POWER DOOR LOCK SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Monitor item “operation” |  | Content |
|---|---|---|
| DOOR SW-AS | “ON/OFF” | Indicates [ON/OFF] condition of passenger side door switch. |
| BACK DOOR SW*¹ | “ON/OFF” | Indicates [ON/OFF] condition of back door switch. |
| TRNK OPN MNTR*² | “ON/OFF” | Indicates [ON/OFF] condition of trunk lid opener switch. |

*1: For Coupe *2: For Roadster

# [BL-35] POWER DOOR LOCK SYSTEM › CONSULT-III Function (BCM) › ACTIVE TEST — 2007 350Z service manual, Body, Lock and Security System

| Test item | Content |
|---|---|
| ALL D/LK MTR | This test is able to check all door lock actuators lock operation. These actuators lock when “ON” on CONSULT-III screen is touched. |
| DR D/UN MTR | This test is able to check driver side door lock actuator unlock operation. This actuator unlock when “ON” on CONSULT-III screen is touched. |
| NON DR D/UN | This test is able to check door lock actuators (except driver side door lock actuator) unlock operation. These actuator unlock when “ON” on CONSULT-III screen is touched. |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-36] POWER DOOR LOCK SYSTEM › Trouble Diagnoses Symptom Chart — 2007 350Z service manual, Body, Lock and Security System

| Symptom | Diagnoses service procedure | Reference to page |
|---|---|---|
| Key reminder door system does not operate properly. | 1. Check power supply and ground circuit of BCM. | BL-37 |
| Key reminder door system does not operate properly. | 2. Check key switch (Insert) . | BL-40 |
| Key reminder door system does not operate properly. | 3. Check door switch . | BL-38 |
| Key reminder door system does not operate properly. | 4. Replace BCM. | BCS-17 |
| Power door lock does not operate by door lock and unlock switch on power window main switch or power window sub-switch. | 1. Check power supply and ground circuit of BCM. | BL-37 |
| Power door lock does not operate by door lock and unlock switch on power window main switch or power window sub-switch. | 2. Check door lock and unlock switch . | BL-42 |

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-36] POWER DOOR LOCK SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Symptom | Diagnoses service procedure | Reference to page |
|---|---|---|
| Power door lock does not operate by door lock and unlock switch on power window main switch or power window sub-switch. | 3. Check driver side door lock actuator . | BL-45 |
| Power door lock does not operate by door lock and unlock switch on power window main switch or power window sub-switch. | 4. Check passenger side door lock actuator . | BL-46 |
| Power door lock does not operate by door lock and unlock switch on power window main switch or power window sub-switch. | 5. Replace BCM | BCS-17 |
| Driver side door lock actuator does not operate. | 1. Check power supply and ground circuit of BCM. | BL-37 |
| Driver side door lock actuator does not operate. | 2. Check driver side door lock actuator . | BL-45 |
| Passenger side door lock actuator does not operate. | 1. Check power supply and ground circuit of BCM. | BL-37 |

# [BL-36] POWER DOOR LOCK SYSTEM › Trouble Diagnoses Symptom Chart (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Symptom | Diagnoses service procedure | Reference to page |
|---|---|---|
| Passenger side door lock actuator does not operate. | 2. Check passenger side door lock actuator . | BL-46 |
| Power door lock does not operate by door key cylinder operation, but operates by door lock and unlock switch. | 1. Check power supply and ground circuit of BCM. | BL-37 |
| Power door lock does not operate by door key cylinder operation, but operates by door lock and unlock switch. | 2. Check door key cylinder switch . | BL-47 |
| Power door lock does not operate by door key cylinder operation, but operates by door lock and unlock switch. | 3. Replace power window main switch. | — |
| Back door opener does not operate. | 1. Check power supply and ground of BCM. | BL-37 |
| Back door opener does not operate. | 2. Check back door opener switch . | BL-48 |
| Back door opener does not operate. | 3. Check back door opener actuator . | BL-50 |

# [BL-37] POWER DOOR LOCK SYSTEM › Check Power Supply and Ground Circuit of BCM › CHECK FUSE › 1. FUSE INSPECTION — 2007 350Z service manual, Body, Lock and Security System

1. Turn ignition switch OFF.
2. Check the following.
• 40A fusible link (letter F , located in the fuse and fusible link box)
• 10A fuse [No.18, located in the fuse block (J/B)]
**NOTE:**
Refer to BL-21, "Component Parts and Harness Connector Location" . OK or NG
  OK    >> GO TO 2.
  NG    >> If fuse is blown, be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-
          4, "POWER SUPPLY ROUTING CIRCUIT" .

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-37] POWER DOOR LOCK SYSTEM › Check Power Supply and Ground Circuit of BCM › CHECK FUSE › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

1. Disconnect BCM connector.
2. Check voltage between BCM harness connector M91 terminal 42, 55 and ground.
        **42 (GY) - Ground    : Battery voltage**
[Figure PIIA6374E. Text in the figure: DISCONNECT; H.S.; BCM connector; 42,55.]
        **55 (R) – Ground    : Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> Check BCM power supply circuit for open or short.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-37] POWER DOOR LOCK SYSTEM › Check Power Supply and Ground Circuit of BCM › CHECK FUSE › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Body, Lock and Security System

Check continuity between BCM harness connector M91 terminal 52 and ground.
        **52 (B) – Ground    Continuity should exist.**
[Figure PIIA9326E. Text in the figure: DISCONNECT; H.S.; BCM connector.]
OK or NG
  OK    >> Power supply and ground circuit is OK.
  NG    >> Check BCM ground circuit for open or short.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.
