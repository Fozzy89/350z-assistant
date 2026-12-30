# [BL-21 to BL-30] POWER DOOR LOCK SYSTEM — Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-21 to BL-30 (BL.pdf pages 21–30), parts group 24814, Revision: 2006 November. Part 1 of 4 of the topic “POWER DOOR LOCK SYSTEM”.

In this file: Component Parts and Harness Connector Location (BL-21); System Description (BL-23); Schematic (BL-25); Wiring Diagram — D/LOCK — /For Coupe (BL-26).

# [BL-21] POWER DOOR LOCK SYSTEM › Component Parts and Harness Connector Location › FOR COUPE — 2007 350Z service manual, Body, Lock and Security System

[Figure image 680. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Battery; View with dash side; 40A; LH removed; Front; -10A; Fuse and fusible; Fuse block-; link box; (J/B); BCM (Body Control Module); Fuse block (J/B) fuse layout; B83; 06W0; M91; Key switch; Driver side; Passenger side; door switch; B17; B23; Key switch connector; M25; Power window main switch; Power window sub-switch; (Door lock and unlock switch); D7; Outside; D37; handle; Door key; cylinder; switch; D12; Driver sidel; door lock actuator; D11; Back door; View with luggage finisher rear; opener; Back door switch; actuator; T11; T12; Back door opener switch;
[Figure image 680, text continued: T103.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-23] POWER DOOR LOCK SYSTEM › System Description — 2007 350Z service manual, Body, Lock and Security System

Power is supplied at all times
• through 40A fusible link (letter F , located in the fuse and fusible link box)
• to BCM terminal 55,
• through 10A fuse [No.18, located in the fuse block (J/B)]
• to BCM terminal 42,
• through 10A fuse [No.21, located in the fuse block (J/B)]
• to key switch terminal 2.
When ignition key inserted, power is supplied
• through key switch terminal 1
• to BCM terminal 37.
Ground is supplied
• to terminal 52 of BCM
• through body grounds M30 and M66.
When the door is locked or unlocked with power window main switch (door lock and unlock switch), ground is supplied
• to power window main switch (door lock and unlock switch) terminal 15
• through body grounds M30 and M66.
Power window main switch (door lock and unlock switch) operation signal is supplied
• through power window main switch (door lock and unlock switch) terminal 12.
• to BCM terminal 22

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-23] POWER DOOR LOCK SYSTEM › System Description (continued) — 2007 350Z service manual, Body, Lock and Security System

When the door is locked or unlocked with power window sub-switch (door lock and unlock switch), ground is supplied
• to power window sub-switch (door lock and unlock switch) terminal 11
• through body grounds M30 and M66.
Power window sub-switch (door lock and unlock switch) operation signal is supplied
• through power window sub-switch (door lock and unlock switch) terminal 16.
• to BCM terminal 22
When the door is locked with door key cylinder switch, ground is supplied
• to power window main switch (door lock and unlock switch) terminal 6
• through door key cylinder switch terminals 3 and 2 and
• through body grounds M30 and M66.
Door key cylinder switch operation signal is supplied
• through power window main switch (door lock and unlock switch) terminal 12
• to BCM terminal 22.
When the door is unlocked with door key cylinder switch, ground is supplied
• to power window main switch (door lock and unlock switch) terminal 7
• through door key cylinder switch terminals 1 and 2 and
• through body grounds M30 and M66.

# [BL-23] POWER DOOR LOCK SYSTEM › System Description (continued) — 2007 350Z service manual, Body, Lock and Security System

Door key cylinder switch operation signal is supplied
• through power window main switch (door lock and unlock switch) terminal 12
• to BCM terminal 22.
BCM is connected to power window main switch (door lock and unlock switch) and power window sub-switch (door lock and unlock switch) as serial link.

# [BL-24] POWER DOOR LOCK SYSTEM › System Description › POWER WINDOW SERIAL LINK — 2007 350Z service manual, Body, Lock and Security System

Power window main switch, power window sub-switch and BCM transmit and receive the signal by power window serial link. The under mentioned signal is transmitted from power window main switch to BCM.
• Door lock and unlock switch signal.
The under mentioned signal is transmitted from power window sub-switch to BCM.
• Door lock and unlock switch signal.
**OUTLINE**
**Functions available by operating the door lock and unlock switches on driver's door and passenger's door**
• With the locking operation of door lock and unlock switch, door lock actuators of driver's and passenger's doors are locked.
• With the unlocking operation of door lock and unlock switch, door lock actuators of driver's and passenger's doors are unlocked.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-24] POWER DOOR LOCK SYSTEM › System Description › OUTLINE › Functions available by operating the key cylinder switch — 2007 350Z service manual, Body, Lock and Security System

• With the locking operation of door key cylinder, door lock actuators of all doors are locked.
• When door key cylinder is unlocked, door lock actuator (driver side) is unlocked.
• When door key cylinder is unlocked for the second time within 5 seconds after the first unlock operation, door lock actuators on driver's and passenger's doors are unlocked.
Unlock mode can be changed by using CONSULT-III “WORK SUPPORT” mode in “DOOR LOCK-UNLOCK SET”. Refer to BL-35, "WORK SUPPORT" .

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-24] POWER DOOR LOCK SYSTEM › System Description › OUTLINE › Key reminder door system — 2007 350Z service manual, Body, Lock and Security System

When door lock and unlock switch is operated to lock doors with ignition key put in key cylinder and driver's and passenger's door open, driver and passenger door lock actuators are locked and then unlocked.
**Back door opener operation/For coupe**
When back door opener switch is ON with driver's door unlocked, ground is supplied
• to BCM terminal 68
• through back door opener actuator terminals 1 and 2 and
• through body grounds B5, B6, D105 and T14
Then back door opener actuator opens back door.

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-25] POWER DOOR LOCK SYSTEM › Schematic — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT0949E. Text read from the wiring diagram (labels only, connections are in the drawing): To power window system; : Coupe models; CP; CH; 58; PASSENGER; SWITCH; BACK DOOR; ACTUATOR:; OPENER; 68; 12; PASSENGER SIDE; LOCK ACTUATOR; DRIVER; SIDE; DOOR; 51; 62; system; CONNECTOR; CAN; DATA LINK; DRIVER SIDE DOOR LOCK ACTUATOR; 50; BCM (BODY CONTROL MODULE); DATA LINE; STROKE; 40; DOOR KEY CYLINDER SWITCH; UNLOCK; BETWEEN FULL; STROKE AND N; UNLOCKED; UNLOCK SENSOR :; 39; SWITCH :; LOCKED; POWER WINDOW SUB-SWITCH; POWER WINDOW MAIN SWITCH; LOCK; 30; 15; DOOR LOCK AND; UNLOCK SWITCH;
[Wiring diagram TIWT0949E, text continued: STROH; FUSE; KEY; 37; 16; 42; FUSIBLE; LINK; BATTERY; 52.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-26] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1566E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-D/LOCK-01; BATTERY; :DATA LINE; REFER TO PG-POWER.; 40A; 10A; FUSE BLOCK; 18; 21; (J/B); M4; M5; 1A; 4B; GY; PU; KEY; INSERTED; SWITCH; M25; E108; REMOVED; 71G; M15; B/R; 55; 42; 37; BAT; KEY SW; BCM; (F/L); (FUSE); (BODY CONTROL; MODULE); GND; CAN-H; CAN-L; M90; M91; 52; 39; 40; TO LAN-CAN; 14;
[Wiring diagram TIWT1566E, text continued: DATA LINK; CONNECTOR; M8; M30; M66; REFER TO THE FOLLOWING.; 161514131211109; -SUPER MULTIPLE; 76; 543; BR; JUNCTION (SMJ); -FUSE BLOCK-; JUNCTION BOX (J/B); -ELECTRICAL; UNITS.]

Everyday words: door won't lock, power locks do not work, door lock actuator, door handle, lock cylinder, door latch, door won't open.

# [BL-27] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1567E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-D/LOCK-02; BCM; (BODY CONTROL; MODULE); DOOR; BACK; M90; B83; SW (DR); SW (AS); DOOR SW; 58; 62; 12; R/W; B44; 28; T2; OPEN; SWITCH; T12; 44J; M12; CLOSED; B1; TO BL-D/LOCK-05; DRIVER; PASSENGER; SIDE; B17; B23; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 10; 11; 13; 14; 15; 16; JUNCTION (SMJ); 17; 18; 19; 20; 21;
[Wiring diagram TIWT1567E, text continued: 22; 23; 24; 25; 26; 27; 29; 30; 31; 32; -ELECTRICAL; UNITS.]

# [BL-28] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1568E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-D/LOCK-03; BCM; POWER WINDOW; (BODY CONTROL; MODULE); POWER SUPPLY; SERIAL LINK; (BAT); M90; M91; 22; 54; TO GW-WINDOW; M11; M74; 8K; 8L; PU/W; D1; SB; D31; 12; 16; CPU; MAIN SWITCH; SUB-SWITCH; (DOOR LOCK AND; UNLOCK SWITCH); LOCK; UNLOCK; D7; D37; KEY CYL; GND; LOCK SW; UNLOCK SW; 15; 11; B/R; 31L; BETWEEN; FULL; STROKE; AND N; DOOR;
[Wiring diagram TIWT1568E, text continued: SWITCH; KEY CYLINDER; D12; 31K; M30; M66; REFER TO THE FOLLOWING.; 21; -SUPER MULTIPLE; 161514131211; 10; BR; JUNCTION (SMJ); -ELECTRICAL; UNITS.]

# [BL-29] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1569E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-D/LOCK-04; DOOR; BCM; UNLOCK; LOCK; (BODY CONTROL; MODULE); OUTPUT; (DR); (ALL); (AS); M91; 44; 50; 51; PU; W/R; M11; M74; 34K; 33K; 34L; 33L; D1; GY; D31; PASSENGER SIDE; LOCK ACTUATOR; LOCK UNLOCK; D40; DRIVER SIDE; D11; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; JUNCTION (SMJ); -ELECTRICAL UNITS.]

# [BL-30] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2262E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-D/LOCK-05; BCM; DOOR; BACK; (BODY CONTROL; MODULE); BACK DOOR; OPENER; OPENER SW; OUTPUT; M90; B83; 30; 68; L/R; W/G; 43J; M12; 79J; 6K; M11; B1; D1; R/Y; OR; B44; 14; T2; 13; T15; T101; ON; ACTUATOR; (PUSHED); SWITCH; OFF; (RELEASED); T103; DRIVER; SIDE; LOCK; UNLOCKED; (UNLOCK; LOCKED; SENSOR);

# [BL-30] POWER DOOR LOCK SYSTEM › Wiring Diagram — D/LOCK — /For Coupe (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2262E, text continued: D11; 31K; TO BL-D/LOCK-02; IB; D102; T1; B43; B39; M30; M66; B5; B6; D105; REFER TO THE FOLLOWING.; 10; 11; 12; 15; 16; T11; JUNCTION (SMJ); -SUPER MULTIPLE; 17; 18; 19; 20; 21; 22; 23; 24; 25; 26; 27; 28; 29; 31; 32; -ELECTRICAL; UNITS; GY.]
