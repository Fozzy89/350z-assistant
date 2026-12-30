# [WW-4 to WW-9] FRONT WIPER AND WASHER SYSTEM — Components Parts and Harness Connector Location — 2007 350Z service manual, Wiper, Washer and Horn — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WW (Wiper, Washer and Horn), WW-4 to WW-9 (WW.pdf pages 4–9), parts group 28810, Revision: 2006 November. Part 1 of 5 of the topic “FRONT WIPER AND WASHER SYSTEM”.

In this file: Components Parts and Harness Connector Location (WW-4); System Description (WW-4).

# [WW-4] FRONT WIPER AND WASHER SYSTEM › Components Parts and Harness Connector Location — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKID0828E. Text in the figure: View with dash side LH removed; IPDM E/R; Fuse block(J/B); Hood; E7; E8; /opener handle; E9; BCM (Body; control module); Dáta link; Fuse, fusible link; connector; and relay box; 060; M91; M8; Combination switch; Front wiper motor; (Lighting switch)M29; (Wiper switch)M29; E52; 888.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-4] FRONT WIPER AND WASHER SYSTEM › System Description — 2007 350Z service manual, Wiper, Washer and Horn

• All front wiper relays (HI, LO) are included in IPDM E/R (intelligent power distribution module engine room).
• Wiper switch (combination switch) is composed of a combination of 5 output terminals and 5 input terminals. Terminal combination status is read by BCM (body control module) when switch is turned ON.
• BCM controls front wiper LO, HI, and INT (intermittent) operation.
• IPDM E/R operates wiper motor according to CAN communication signals from BCM.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-4] FRONT WIPER AND WASHER SYSTEM › System Description › OUT LINE — 2007 350Z service manual, Wiper, Washer and Horn

Power is supplied at all times
• to ignition relay, located in IPDM E/R, from battery direct
• through 40 A fusible link [letter F, located in fuse, fusible link and relay box]
• to BCM terminal 55,
• through 10 A fuse [No.18 located in fuse block (J/B)]
• to BCM terminal 42,
• through 30 A fuse [No.73 located in IPDM E/R]
• to front wiper relay, located in IPDM E/R,
• through 15 A fuse [No.78 located in IPDM E/R]
• to CPU (central processing unit) located in IPDM E/R,
• through 10 A fuse [No.71 located in IPDM E/R]
• to CPU located in IPDM E/R.
When ignition switch is in ON or START position, power is supplied
• to ignition relay, located in IPDM E/R,
• through 10 A fuse [No.1 located in fuse block (J/B)]
• to BCM terminal 38,
• through ignition relay, located in IPDM E/R
• to front wiper relay, located in IPDM E/R
• to front wiper high relay, located in IPDM E/R

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-4] FRONT WIPER AND WASHER SYSTEM › System Description › OUT LINE (continued) — 2007 350Z service manual, Wiper, Washer and Horn

• to CPU located in IPDM E/R,
• through 10 A fuse [No.84 located in IPDM E/R]
• through IPDM E/R terminal 44

# [WW-5] FRONT WIPER AND WASHER SYSTEM › System Description › OUT LINE (continued) — 2007 350Z service manual, Wiper, Washer and Horn

• to front washer pump terminal 2.
Ground is supplied
• to BCM terminal 52
• through grounds M30 and M66,
• to IPDM E/R terminals 38 and 60
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone),
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to combination switch terminal 12
• through grounds M30 and M66.

# [WW-5] FRONT WIPER AND WASHER SYSTEM › System Description › LOW SPEED WIPER OPERATION — 2007 350Z service manual, Wiper, Washer and Horn

When the front wiper switch is in low position, BCM detects low speed wiper ON signal by BCM wiper switch reading function. BCM sends front wiper request signal (LOW) with CAN communication line
• from BCM terminals 39 and 40
• to IPDM E/R terminals 48 and 49.
When the IPDM E/R receives front wiper request signal (LOW), it turns ON front wiper relay, located in the IPDM E/R, power is supplied
• to front wiper motor terminal 3
• through IPDM E/R terminal 21 and front wiper high relay and front wiper relay.
Ground is supplied
• to front wiper motor terminal 4
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone),
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).
With power and ground is supplied, front wiper motor operates at low speed.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-5] FRONT WIPER AND WASHER SYSTEM › System Description › HIGH SPEED WIPER OPERATION — 2007 350Z service manual, Wiper, Washer and Horn

When the front wiper switch is in high position, BCM detects high speed wiper ON signal by BCM wiper switch reading function. BCM sends front wiper request signal (HI) with CAN communication line
• from BCM terminals 39 and 40
• to IPDM E/R terminals 48 and 49.
When the IPDM E/R receives front wiper request signal (HI), it turns ON front wiper relay, located in IPDM E/ R, power is supplied
• to front wiper motor terminal 2
• through IPDM E/R terminal 31 and front wiper high relay and front wiper relay.
Ground is supplied
• to front wiper motor terminal 4
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone),
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).
With power and ground is supplied, front wiper motor operates at high speed.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-5] FRONT WIPER AND WASHER SYSTEM › System Description › INTERMITTENT OPERATION — 2007 350Z service manual, Wiper, Washer and Horn

Front wiper intermittent operation delay interval is determined from a combination of 3 switches (intermittent operation dial position 1, 2, and 3) and vehicle speed signal. After each intermittent operation delay interval, BCM sends front wiper request signal to IPDM E/R.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-6] FRONT WIPER AND WASHER SYSTEM › System Description › INTERMITTENT OPERATION › Wiper Dial Position Setting — 2007 350Z service manual, Wiper, Washer and Horn

| Wiper dial position | Intermittent operation interval | Combination switch |  |  |
|---|---|---|---|---|
| Wiper dial position | Intermittent operation interval | Intermittent operation dial position 1 | Intermittent operation dial position 2 | Intermittent operation dial position 3 |
| 1 | Short ↑ ↓ Long | ON | ON | ON |
| 2 | Short ↑ ↓ Long | ON | ON | OFF |
| 3 | Short ↑ ↓ Long | ON | OFF | OFF |
| 4 | Short ↑ ↓ Long | OFF | OFF | OFF |
| 5 | Short ↑ ↓ Long | OFF | OFF | ON |
| 6 | Short ↑ ↓ Long | OFF | ON | ON |
| 7 | Short ↑ ↓ Long | OFF | ON | OFF |

Example: For wiper dial position 1 Using combination switch reading function, BCM detects ON/OFF status of intermittent operation dial positions 1, 2, and 3. When combination switch status is as listed below, BCM determines that it is wiper dial position 1.
• Intermittent operation dial position 1: ON (Continuity exists between combination switch output 3 and input 1.)

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-6] FRONT WIPER AND WASHER SYSTEM › System Description › INTERMITTENT OPERATION › Wiper Dial Position Setting (continued) — 2007 350Z service manual, Wiper, Washer and Horn

• Intermittent operation dial position 2: ON (Continuity exists between combination switch output 5 and input 1.)
• Intermittent operation dial position 3: ON (Continuity exists between combination switch output 4 and input 2.)
BCM determines front wiper intermittent operation delay interval from wiper dial position 1 and vehicle speed, and sends wiper request signal (INT) to IPDM E/R.
**AUTO STOP OPERATION**
With wiper switch turned OFF, wiper motor will continue to operate until wiper arms reach windshield base. When the wiper arms are not located at base of windshield with wiper switch OFF, ground is provided
• from IPDM E/R terminal 21
• to front wiper motor terminal 3, in order to continue wiper motor operation at low speed
When the wiper arms reach base of windshield, front wiper motor terminals 1 and 4 are connected, and ground is supplied
• to IPDM E/R terminal 32
• through front wiper motor terminals 1 and 4
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone),

# [WW-6] FRONT WIPER AND WASHER SYSTEM › System Description › AUTO STOP OPERATION (continued) — 2007 350Z service manual, Wiper, Washer and Horn

• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).
Then the IPDM E/R sends auto stop operation signal to BCM with CAN communication. When the BCM receives auto stop operation signal, BCM sends wiper stop signal to IPDM E/R with CAN communication line. IPDM E/R stops wiper motor. Wiper motor will then stop wiper arms at the STOP position.
**WASHER OPERATION**
When the wiper switch is in front wiper washer position, BCM detect front wiper washer signal by BCM wiper switch reading function (Refer to WW-7, "COMBINATION SWITCH READING FUNCTION" ). Combination switch ground is supplied
• to front washer pump terminal 1
• through combination switch terminal 11
• to combination switch terminal 12
• through grounds M30 and M66.
With ground is supplied, front washer pump is operated. When the BCM detects that front washer pump has operated for 0.4 seconds or longer, BCM operates front wiper motor for low speed. When the BCM detects washer switch is OFF, low speed operation cycles approximately 2 times and stops.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-7] FRONT WIPER AND WASHER SYSTEM › System Description › MIST OPERATION — 2007 350Z service manual, Wiper, Washer and Horn

When the wiper switch is turned to the mist position, wiper low speed operation cycles once and then stops. For additional information about wiper operation under this condition, refer to WW-5, "LOW SPEED WIPER OPERATION" . If switch is held in mist position, low speed operation continues.
**FAIL-SAFE FUNCTION**
If an abnormality occurs in CAN communications, IPDM E/R holds the condition just before fail-safe status is initiated until ignition switch is turned off. (If wipers were operating in LO just before the initiation of fail-safe status, they continue to operate in LO until ignition switch is turned OFF)

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-7] FRONT WIPER AND WASHER SYSTEM › System Description › COMBINATION SWITCH READING FUNCTION › Description — 2007 350Z service manual, Wiper, Washer and Horn

• BCM reads combination switch (wiper) status, and controls related systems such as headlamps and wipers, according to the results.
• BCM reads information of a maximum of 20 switches by combining five output terminals (OUTPUT 1 - 5) and five input terminals (INPUT 1 - 5).
**Operation Description**
• BCM activates transistors of output terminals (OUTPUT 1 - 5) periodically, and allows current to flow in turn.
• If any (1 or more) switches are turned ON, circuit of output terminals (OUTPUT 1 - 5) and input terminals (INPUT 1 - 5) becomes active.
• At this time, transistors of output terminals (OUTPUT 1 - 5) are activated to allow current to flow. When voltage of input terminals (INPUT 1 - 5) corresponding to that switch changes, interface in BCM detects voltage change, and BCM determines that switch is ON.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-7] FRONT WIPER AND WASHER SYSTEM › System Description › COMBINATION SWITCH READING FUNCTION › Operation Description (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIC4861E. Text in the figure: BCM; Combination switch; Output 1; TURN RH; TURN LH; FR WIPER LOW; FR WASHER; Output 2; PASSING; HEADLAMP 1; FR WIPER INT; FR WIPER HI; Output 3; HI BEAM; HEADLAMP 2; RR WASHER; INT VOLUME 1; Output 4; INT VOLUME 3; RR WIPER INT; Output 5; CPU; RR WIPER; INT VOLUME 2; VF; LIGHTING SW; WIPER SW; Input 1; Input 2; Input 3; I/F; /F; Input 4; Input 5; 1 : LIGHTING SWITCH 1ST POSITION.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-8] FRONT WIPER AND WASHER SYSTEM › System Description › BCM - Operation Table of Combination Switches — 2007 350Z service manual, Wiper, Washer and Horn

BCM reads operation status of combination switch using combinations shown in table below.
[Figure PKIC4963E. Text in the figure: COMB SW; OUTPUT 1; OUTPUT 2; OUTPUT 3; OUTPUT 4; OUTPUT 5; ON; OFF; FR; INT; RR; INPUT 1; WIPER; VOLUME; HI ON; HI OFF; 1 ON; 1 OFF; INT ON; INT OFF; 2 ON; 2 OFF; INPUT 2; WASHER; 3 ON; 3 OFF; INPUT 3; LOW ON; LOW OFF; TURN LH; PASSING; HEAD-; INPUT 4; LAMP; HI; TURN RH; BEAM; LIGHTING; SW; INPUT 5; (1st) ON; (1st) OFF.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-8] FRONT WIPER AND WASHER SYSTEM › System Description › BCM - Operation Table of Combination Switches › Sample Operation: (When Wiper Switch Turned to LOW Position) — 2007 350Z service manual, Wiper, Washer and Horn

• When wiper switch is turned to LOW position, front wiper LOW contact in combination switch turns ON. At this time if OUTPUT 1 transistor is activated, BCM detects that voltage changes in INPUT 3.
• When BCM detects that voltage changes in INPUT 3 while OUTPUT 1 transistor is ON, it judges that front wiper switch is in LOW position. Then BCM sends front wiper request signal (LO) to IPDM E/R using CAN communication.
• If BCM detects that voltage changes in INPUT 3 when OUTPUT 1 transistor is activated again, it recognizes that wiper switch is still in LOW position.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-8] FRONT WIPER AND WASHER SYSTEM › System Description › BCM - Operation Table of Combination Switches › Sample Operation: (When Wiper Switch Turned to LOW Position) (continued) — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIC4862E. Text in the figure: BCM; Combination switch; Output 1; TURN LH; TURN RH; FR WIPER LOW; FR WASHER; Output 2; HEADLAMP 1; PASSING; FR WIPER INT; FR WIPER HI; Output 3; HI BEAM; HEADLAMP 2; RR WASHER; INT VOLUME 1; Output 4; INT VOLUME 3; RR WIPER INT; CPU; Output 5; RR WIPER; INT VOLUME 2; LIGHTING SW; WIPER SW; Input 1; I/F; Input 2; /F; Input 3; Input 4; Input 5; 1 : LIGHTING SWITCH 1ST POSITION.]

# [WW-9] FRONT WIPER AND WASHER SYSTEM › System Description › BCM - Operation Table of Combination Switches › Sample Operation: (When Wiper Switch Turned to LOW Position) (continued) — 2007 350Z service manual, Wiper, Washer and Horn

**NOTE:**
Each OUTPUT terminal transistor is activated at 10 ms intervals. Therefore after switch is turned ON, electrical loads are activated with time delay. But this time delay is so short that it cannot be detected by human senses.
**Operation Mode**
The combination switch reading function has the operation modes shown below.
1. Normal status
– When BCM is not in sleep status, OUTPUT terminals (1 - 5) each turn ON-OFF every 10 ms.
2. Sleep status
– When BCM is in sleep status BCM enters low power mode. OUTPUT (1 - 5) turn ON-OFF every 60 ms, and only input from light switch system is accepted.
[Figure PKIC4919E. Text in the figure: Nomal; 10ms; Sleep; 60ms; status; ON; Output 1 OFF; Output 2 OFF; Output 3 OFF; NO; Output 4 OFF; _NO; Output 5 OFF; Input 1 OFF; Input 2 OFF; Input 3 OFF; Input 4 OFF; Input 5 OFF; : Reading data.]
