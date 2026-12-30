# [BL-59 to BL-64] REMOTE KEYLESS ENTRY SYSTEM — Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-59 to BL-64 (BL.pdf pages 59–64), parts group 28596, Revision: 2006 November. Part 1 of 5 of the topic “REMOTE KEYLESS ENTRY SYSTEM”.

In this file: Component Parts and Harness Connector Location (BL-59); System Description (BL-61); CAN Communication System Description (BL-63); CAN Communication Unit (BL-63); Schematic (BL-64).

# [BL-59] REMOTE KEYLESS ENTRY SYSTEM › Component Parts and Harness Connector Location › FOR COUPE — 2007 350Z service manual, Body, Lock and Security System

[Figure image 866. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Battery; 40A; 10A; -10A; Horn relay; E21; 15A; 10A-; Fuse and fusible; Fuse block (J/B) fuse layout; link box; IPDM E/R fuse layout; View with steering lower column,; View with dash side LH removed; View with cowl top removed; cover removed; IPDM E/R; Fuse block (J/B); E8; E9; Front; BCM; (Body Control; Module); B83; M90; M91; Key switch connector; M25; View with luggage finisher rear; Back door switch; T12; Driver side; Passenger side; door switch; B17; B23; View with front bumper removed; View with instrument passenger panel; lower removed; Horn (High) E35; E36; Hood opener handle; Data link; connector;
[Figure image 866, text continued: Horn (Low)E32; E33; Remote keyless entry receiver; M78.]

Everyday words: key fob, remote does not unlock.

# [BL-61] REMOTE KEYLESS ENTRY SYSTEM › System Description › INPUTS — 2007 350Z service manual, Body, Lock and Security System

Power is supplied at all times
• through 40A fusible link (letter F , located in the fuse and fusible link box)
• to BCM terminal 55,
• through 10A fuse [No.18, located in the fuse block (J/B)]
• to BCM terminal 42,
• through 10A fuse [No. 21, located in the fuse block (J/B)]
• to key switch terminal 2.
When the ignition switch is ON or START position, power is supplied
• through 10A fuse [No.1, located in the fuse block (J/B)]
• to BCM terminal 38.
When the ignition switch is ACC or ON position, power is supplied
• through 10A fuse [No. 6, located in the fuse block (J/B)]
• to BCM terminal 11.
Ground is supplied
• to BCM terminal 52
• through body grounds M30 and M66.
When the driver side door switch is ON (door is OPEN), ground is supplied
• to BCM terminal 62
• through driver side door switch terminal 1 and
• through driver door switch case ground.
When the passenger side door switch is ON (door is OPEN), ground is supplied

Everyday words: key fob, remote does not unlock.

# [BL-61] REMOTE KEYLESS ENTRY SYSTEM › System Description › INPUTS (continued) — 2007 350Z service manual, Body, Lock and Security System

• to BCM terminal 12
• through passenger side door switch terminal 1 and
• through passenger side door switch case ground.
When the back door switch (For coupe models) is ON (door is OPEN), ground is supplied
• to BCM terminal 58
• through the back door switch terminals 1 and 3 and
• through body grounds B5, B6, D105 and T14.
When the trunk lid lock assembly (trunk room lamp switch) (For roadster models) is ON (trunk is OPEN), ground is supplied
• to BCM terminal 57
• through the trunk room lamp switch terminals 3 and 1 and
• through body grounds B5,B6 and T14.
When the key switch is ON (key is inserted in ignition key cylinder), power is supplied
• through key switch terminals  2 and 1
• to BCM terminal 37.
Key fob signal is inputted to remote keyless entry receiver (the antenna of the system is built in remote keyless entry receiver). Remote keyless entry receiver sends keyfob signal
• to BCM terminal 20
• from remote keyless entry receiver terminal 2.
The remote keyless entry system controls operation of the

# [BL-61] REMOTE KEYLESS ENTRY SYSTEM › System Description › INPUTS (continued) — 2007 350Z service manual, Body, Lock and Security System

• power door lock
• hazard and horn reminder
• auto door lock
• interior lamp and step lamp
• panic alarm

# [BL-62] REMOTE KEYLESS ENTRY SYSTEM › System Description › INPUTS (continued) — 2007 350Z service manual, Body, Lock and Security System

• back door opener (For coupe)
• trunk lid opener (For roadster)
• keyless power window down (open)
**OPERATION PROCEDURE**
**Power Door Lock Operation**
BCM receives a LOCK signal from key fob. BCM locks all doors receiving of LOCK signal from key fob. When an UNLOCK signal is sent from key fob once, driver's door will be unlocked. Then, if an UNLOCK signal is sent from key fob again within 5 seconds, all other doors will be unlocked.

# [BL-62] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Hazard Reminder — 2007 350Z service manual, Body, Lock and Security System

When the doors are locked or unlocked by key fob, power is supplied to hazard warning lamp and it flashes as follows
• LOCK operation: C mode (flash twice) or S mode (flash twice)
• UNLOCK operation: C mode (flash once) or S mode (does not flash)
**Horn Reminder**
BCM output to IPDM E/R for horn reminder signal as DATA LINE (CAN H line and CAN L line). The horn reminder has C mode (horn chirp mode) and S mode (non-horn chirp mode).
**Operating function of hazard and horn reminder**

|  | C mode |  | S mode |  |
|---|---|---|---|---|
| Remote controller operation | Lock | Unlock | Lock | Unlock |
| Hazard warning lamp flash | Twice | Once | Twice | — |
| Horn sound | Once | — | — | — |

Hazard and horn reminder does not operate if any door switch is ON (any door is OPEN).
**How to change hazard and horn reminder mode**
    **With CONSULT-III**

Everyday words: key fob, remote does not unlock.

# [BL-62] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Horn Reminder (continued) — 2007 350Z service manual, Body, Lock and Security System

Hazard and horn reminder can be changed using “WORK SUPPORT” mode in “MULTI ANSWER BACK SET”. Refer to BL-73, "Work Support" .
    **Without CONSULT-III**
When LOCK and UNLOCK signals are sent from the key fob for more than 2 seconds at the same time, the hazard and horn reminder mode is changed and hazard warning lamp flashes and horn sounds as follows:
[Figure SEL153WA. Text in the figure: Hazard warning lamp flashes; three times.; C mode; S mode; (Horn chirp mode); (Non-horn chirp mode); and horn sounds once..]

Everyday words: key fob, remote does not unlock.

# [BL-62] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Auto Door Lock Operation — 2007 350Z service manual, Body, Lock and Security System

Auto lock function signal is sent for operation when any of the following signals are not sent within 1 minute after the unlock signal is sent from the key fob:
• when door switch is turned ON for open.
• when the key switch is turned ON.
• when the lock signal is sent from the key fob.
Auto door lock mode can be changed using “WORK SUPPORT” mode in “AUTO LOCK SET”. Refer to BL-73, "Work Support" .

Everyday words: key fob, remote does not unlock.

# [BL-63] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Interior Lamp and Step Lamp Operation — 2007 350Z service manual, Body, Lock and Security System

When the following conditions come:
• condition of interior lamp switch is DOOR position;
• door switch OFF (when all the doors are closed);
Remote keyless entry system turns on interior lamp (for 30 seconds) with input of UNLOCK signal from key fob. For detailed description, refer to LT-130, "MAP LAMP TIMER OPERATION" .
**Panic Alarm Operation**
When key switch is OFF (when ignition key is not inserted in key cylinder), BCM turns on and off horn and headlamp intermittently with input of PANIC ALARM signal from key fob. The alarm automatically turns off after 25 seconds or when BCM receives any signal from key fob. For detailed description, refer to BL-128, "PANIC ALARM OPERATION" .

Everyday words: key fob, remote does not unlock.

# [BL-63] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Back Door Operation/For Coupe — 2007 350Z service manual, Body, Lock and Security System

When a BACK DOOR OPEN signal is sent with key OFF (ignition key removed from key cylinder) from key fob, power is supplied through BCM terminal 19. When power and ground are supplied, back door opener actuator opens back door.
**Trunk Opener Operation/For Roadster**
When a TRUNK OPEN signal is sent with key OFF (ignition key removed from key cylinder) from key fob, power is supplied through BCM terminal 19. When power and ground are supplied, trunk lid opener actuator opens trunk.

Everyday words: key fob, remote does not unlock.

# [BL-63] REMOTE KEYLESS ENTRY SYSTEM › System Description › OPERATION PROCEDURE › Keyless Power Window Down (open) Operation — 2007 350Z service manual, Body, Lock and Security System

When key fob unlock switch is turned ON with ignition switch OFF, and key fob unlock switch is detected to be on continuously for 3 seconds, the driver's door and passenger's door power windows are simultaneously opened. Power window is operated to open and the operation continues as long as the key fob unlock switch is pressed.

Everyday words: key fob, remote does not unlock.

# [BL-63] REMOTE KEYLESS ENTRY SYSTEM › CAN Communication System Description — 2007 350Z service manual, Body, Lock and Security System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: key fob, remote does not unlock.

# [BL-63] REMOTE KEYLESS ENTRY SYSTEM › CAN Communication Unit — 2007 350Z service manual, Body, Lock and Security System

Refer to LAN-4, "CAN Communication System"

Everyday words: key fob, remote does not unlock.

# [BL-64] REMOTE KEYLESS ENTRY SYSTEM › Schematic — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2193E. Text read from the wiring diagram (labels only, connections are in the drawing): FUSE; : Roadster models; ELLIGENT POWER DISTRIBUTION; : Coupe models; MODULE ENGINE ROOM) (CPU); CAN system; CONNECTOR; DATA LINK; HORN; (LOW); CP; RS; To headlamp; (HORN RELAY); system; FEUS LLINK; FUSE AND; (HGH); IPDM E/R; BLO; INTE; DATA LINE; To turn signal and; hazard warning; lamp system; To interior; room lamp; 39 40; To back door; opener system; To power; door lock; To trunk; 48; 41; 46; 54 22 68 44 50 51; 45; REMOTE KEYLESS; ENTRY RECEIVER; 18; 20; BCM (BODY CONTROL MODULE); IGNITION SWITCH; 19;
[Wiring diagram TIWT2193E, text continued: BACK DOOR; ON or START; SWITCH; window; 38; 58; TRUNK LID LOCK; (TRUNK ROOM; LAMP SWITCH); 37; ASSEMBLY; 42; 57; FUSIBLE; PASSENGER; BATTERY; SIDE; OR; 12; /ER; RIVI; ACC or ON; 62; 52.]

Everyday words: key fob, remote does not unlock.
