# [BL-125 to BL-134] VEHICLE SECURITY (THEFT WARNING) SYSTEM — Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-125 to BL-134 (BL.pdf pages 125–134), parts group 28491, Revision: 2006 November. Part 1 of 3 of the topic “VEHICLE SECURITY (THEFT WARNING) SYSTEM”.

In this file: Component Parts and Harness Connector Location (BL-125); System Description (BL-126); CAN Communication System Description (BL-128); CAN Communication Unit (BL-128); Schematic (BL-129); Wiring Diagram — VEHSEC — (BL-130).

# [BL-125] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System

[Figure PIIB9256E. Text in the figure: View with front bumper removed; Battery; Security indicator lamp; M34; Horn relay; E21; Horn (High); E35; E36; 0000; Instrument panel; Horn (Low); E32; E33; and assembly; Fuse and fusible; link box; View with dash side LH removed; View with cowl top removed; Power window main switch; IPDM E/R; (Door lock and unlock switch); D7; Fuse block (J/B); E7; E8; E9; Front; BCM; (Body Control; Module); B83; M90; M91; Power window sub-switch; View with luggage finisher rear; (Coupe models); Back door switch; D37; T12; Driver side door; switch; B17; View with luggage finisher; lower (center) removed;
[Figure PIIB9256E, text continued: Passenger side; door switch; B23; Trunk lid lock assembly; T47; (trunk room lamp switch).]

Everyday words: car alarm, alarm goes off, theft light.

# [BL-126] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › DESCRIPTION › Operation Flow — 2007 350Z service manual, Body, Lock and Security System

[Figure PIIA1367E. Text in the figure: SYSTEM phase; SECURITY indicator lamp output; → DISARMED; ON; T3; T3 = 0.2 sec; T4; T4 = 2.4 sec; OFF; PRE-ARMED; T2 = 30 sec; T2; ARMED; ALARM.]
**Setting the vehicle security system**
**Initial condition**
• Ignition switch is in OFF position.
**Disarmed phase**
• When hood, doors, back door (for Coupe) or trunk (for Roadster) is open, the vehicle security system is set in the disarmed phase on the assumption that the owner is inside or near the vehicle.
• When the vehicle security system is in the disarmed phase, the security indicator lamp blinks every 2.4 seconds.
**Pre-armed phase and armed phase**
When the following operation 1 or 2 is performed, the vehicle security system turns into the “pre-armed” phase. (The security indicator lamp illuminates.)
1. BCM receives LOCK signal from door key cylinder switch or key fob after all doors and back door (for Coupe) or trunk (for Roadster) are closed.

Everyday words: car alarm, alarm goes off, theft light.

(NOT THE END: step 2 and the rest are on [BL-126]. Search for them before giving this procedure.)

# [BL-126] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › DESCRIPTION › Setting the vehicle security system (continued) — 2007 350Z service manual, Body, Lock and Security System

(Step 1 comes before this, on [BL-126].)

2. All doors and back door (for Coupe) or trunk (for Roadster) are closed after doors are locked by key or door lock and unlock switch. The security indicator lamp illuminates for 30 seconds. Then, the system automatically shifts into the “armed” phase.
**Canceling the set vehicle security system**
When one of the following operations is performed, the armed phase is canceled.
1. Unlock the doors with the key or the key fob.
2. Open the back door (for Coupe) or trunk (for Roadster) with the key fob.
3. Turn ignition switch to “ON” or “ACC” position.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-126] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › DESCRIPTION › Canceling the alarm operation of the vehicle security system — 2007 350Z service manual, Body, Lock and Security System

When one of the following operations is performed, the alarm operation is canceled.
• Unlock the door with the key or key fob.
• Open the trunk (for Roadster) with the key fob.
**Activating the alarm operation of the vehicle security system**
Make sure the system is in the armed phase. (The security indicator lamp blinks every 2.4 seconds.) When the following operation 1 or 2 is performed, the system sounds the horns and flashes the headlamps for about 50 seconds.
1. Any door or trunk (for Roadster) is opened during armed phase.

Everyday words: car alarm, alarm goes off, theft light.

(NOT THE END: step 2 and the rest are on [BL-127]. Search for them before giving this procedure.)

# [BL-127] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › DESCRIPTION › Activating the alarm operation of the vehicle security system (continued) — 2007 350Z service manual, Body, Lock and Security System

(Step 1 comes before this, on [BL-126].)

2. Disconnecting and connecting the battery connector before canceling armed phase.
**POWER SUPPLY AND GROUND**
Power is supplied at all times
• through 10A fuse [No.19, located in the fuse block (J/B)]
• to security indicator lamp terminal 1.
Power is supplied at all times
• through 40A fusible link (letter F , located in the fuse and fusible link box)
• to BCM terminal 55
• through 10A fuse [No.18, located in the fuse block (J/B)]
• to BCM terminal 42.
With the ignition switch in the ACC or ON position, power is supplied
• through 10A fuse [No. 6, located in the fuse block (J/B)]
• to BCM terminal 11.
Ground is supplied.
• to BCM terminal 52
• through body grounds M30 and M66.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-127] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › INITIAL CONDITION TO ACTIVATE THE SYSTEM — 2007 350Z service manual, Body, Lock and Security System

The operation of the vehicle security system is controlled by the doors and trunk (for Roadster). To activate the vehicle security system, BCM must receive signals indicating the doors and trunk (for Roadster) are closed and the doors are locked by key or key fob. When a door is open, BCM terminals 12, 65 receives a ground signal from each door switch. When driver side door is unlocked by power window main switch (door lock and unlock switch), BCM terminal 22 receives a signal from terminal 12 of power window main switch. When passenger side door is unlocked by power window sub-switch (door lock and unlock switch), BCM terminal 22 receives a signal from terminal 16 of power window sub-switch. The IPDM E/R then sends a signal to the BCM via CAN communication line. When the back door (for Coupe) or trunk (for Roadster) is open, BCM terminal 57 (for Roadster) or 58 (for Coupe) receives a ground signal
• from terminal 1 of the back door switch (for Coupe) or terminal 3 of trunk lid lock assembly (trunk room lamp switch) (for Roadster)

Everyday words: car alarm, alarm goes off, theft light.

# [BL-127] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › INITIAL CONDITION TO ACTIVATE THE SYSTEM (continued) — 2007 350Z service manual, Body, Lock and Security System

• through body grounds B5, B6,T14, D105 (for Coupe) or B5, B6, T14 (for Roadster).
**VEHICLE SECURITY SYSTEM ALARM OPERATION**
The vehicle security system is triggered by
• opening a driver or passenger side door
• opening the back door (for Coupe)
• opening the trunk (for Roadster)
• detection of battery disconnect and connect.
The vehicle security system will be triggered once the system is in armed phase, When BCM receives a ground signal at terminals 12, 62 (door switch), 57 (trunk room lamp switch) or 58 (back door switch). Power is supplied at all times
• to horn relay terminal 2
• through 15A fuse (No. 35, located in the fuse and fusible link box).

# [BL-127] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › VEHICLE SECURITY SYSTEM ALARM OPERATION (continued) — 2007 350Z service manual, Body, Lock and Security System

When the vehicle security system is triggered, ground is supplied intermittently to both headlamp relay and horn relay. When both headlamp relay (with built-in IPDM E/R) and horn relay are energized and then power is supplied to headlamps (high beam and low beam) and horns (HIGH and LOW). The headlamps flash and the horn sounds intermittently. The alarm automatically turns off after 50 seconds, but will reactivate if the vehicle is tampered with again.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-127] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › VEHICLE SECURITY SYSTEM DEACTIVATION — 2007 350Z service manual, Body, Lock and Security System

To deactivate the vehicle security system, a door must be unlocked or back door (for Coupe) or trunk (for Roadster) must be opened with the key or key fob.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-128] VEHICLE SECURITY (THEFT WARNING) SYSTEM › System Description › VEHICLE SECURITY SYSTEM DEACTIVATION (continued) — 2007 350Z service manual, Body, Lock and Security System

When the key is used to unlock a door, BCM terminal 22 receives signal
• from terminal 12 of the power window main switch (door lock and unlock switch).
When the BCM receives either above signal or unlock signal from key fob, the vehicle security system is deactivated. (Disarmed phase)
**PANIC ALARM OPERATION**
Remote keyless entry system may or may not operate vehicle security system (horn and headlamps) as required. When the panic alarm button on the keyfob is triggered, ground is supplied intermittently to both headlamp relay and horn relay. When both headlamp relay (with built-in IPDM E/R) and horn relay are energized and then power is supplied to headlamps (high beam and low beam) and horns (HIGH and LOW). The headlamp flashes and the horn sounds intermittently. The alarm automatically turns off after 25 seconds or when BCM receives any signal from key fob.

# [BL-128] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CAN Communication System Description — 2007 350Z service manual, Body, Lock and Security System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: car alarm, alarm goes off, theft light.

# [BL-128] VEHICLE SECURITY (THEFT WARNING) SYSTEM › CAN Communication Unit — 2007 350Z service manual, Body, Lock and Security System

Refer to LAN-4, "CAN Communication System" .

Everyday words: car alarm, alarm goes off, theft light.

# [BL-129] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Schematic — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2268E. Text read from the wiring diagram (labels only, connections are in the drawing): To headlamp; and daytime; light system; (Intelligent power distribution module engine room).; HIGH RELAY (*); FUSE; HEADLAMP; * : This relay is built into the IPDM E/R; OW RELAY (*); : Roadster models; : Coupe models; (INTELLIGENT POWER DISTRIBUTION; ENGINE ROOM) (CPU); CP; RS; 00; ON or START; To CAN system; OR; IPDM E/R; DATA; HORN; LOW); E LINK; (HORN RELAY); ▶To horn switch; FUSE AND; FUSIBLE; BLOCK; (HIGH); DATA LINE; SWITCH; REMOTE KEYLESS; ENTRY RECEIVER; 4.0; BACK; 18; 58 39; 20; 19; ASSEMBLY; TRUNK; RUNK; ROOM; SWITCH);

Everyday words: car alarm, alarm goes off, theft light.

# [BL-129] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Schematic (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2268E, text continued: LAMP; STROKE; SECURITY; INDICATOR; FUL; 57; UNLOCK; BETWEEN FULL; STROKE AND N; BCM (BODY CONTROL MODULE); PASSENGER; CYLINDER SWITCH; 23; DOOR KEY; 12; RIVER; 42; OCK; LINK; BATTERY; POWER WINDOW; DOOR LOCK; AND UNLOCK; MAIN SWITCH; 15; SUB-SWITCH; IGNITION SWITCH; ACC or ON; 16; 52.]

# [BL-130] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1584E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-VEHSEC-01; IGNITION SWITCH; BATTERY; ACC OR ON; REFER TO PG-POWER.; FUSE BLOCK; 40A; 10A; (J/B); 18; 19; M4; 1A; 8A; 12A; GY; R/W; LG; E108; SECURITY; 71G; INDICATOR; REMOTE KEYLESS; M15; LAMP; ENTRY RECEIVER; M34; M78; G/OR; 55; 42; 23; 11; 20; BAT; ACC; KEYLESS; SENSOR; BCM; (F/L); (FUSE); TUNER; GND; (BODY CONTROL; OUTPUT;

Everyday words: car alarm, alarm goes off, theft light.

# [BL-130] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1584E, text continued: DOOR; SUPPLY; POWER; SIGNAL; MODULE); SW (DR); SW (AS); M90; M91; B83; 52; 62; 12; M12; 44J; B1; DRIVER; SIDE; PASSENGER; OPEN; SWITCH; CLOSED; B17; B23; M30; M66; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 21; JUNCTION (SMJ); -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL UNITS.]

# [BL-131] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2200E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-VEHSEC-02; BCM; (BODY; CONTROL; BACK DOOR SW :; MODULE); TRUNK SW :; RS; B83; 57; 58; R/W; CP; : COUPE MODELS; : ROADSTER MODELS; B44; 28; T2; TRUNK LID LOCK; ASSEMBLY; BACK; DOOR; OPEN; (TRUNK ROOM; LAMP SWITCH); SWITCH; CLOSED; T47; B61; B43; D102; T23; T1; B39; T14; B5; B6; D105; REFER TO THE FOLLOWING.; -ELECTRICAL UNITS; 10; 11; 12; 13; 14;
[Wiring diagram TIWT2200E, text continued: 15; 16; 17; 18; 19; 20; 21; 22; 23; 24; 25; 26; 27; 29; 30; 31; 32; T12; 1112; GY.]

# [BL-132] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT1586E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-VEHSEC-03; BCM; (BODY CONTROL; MODULE); POWER WINDOW; M90; SERIAL LINK; 22; M11; M74; 8K; 8L; PU/W; D1; D31; SB; 12; 16; CPU; MAIN SWITCH; SUB-SWITCH; (DOOR LOCK AND; UNLOCK SWITCH); LOCK; UNLOCK; D7; D37; KEY CYL; GND; LOCK SW; UNLOCK SW; 15; 11; B/R; 31L; BETWEEN; FULL; STROKE; AND N; DOOR; SWITCH; KEY CYLINDER; D12; 31K; M30;
[Wiring diagram TIWT1586E, text continued: M66; REFER TO THE FOLLOWING.; 21; -SUPER MULTIPLE; 161514131211; 10; BR; JUNCTION (SMJ); -ELECTRICAL UNITS.]

# [BL-133] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2269E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-VEHSEC-04; :DATA LINE; BATTERY; IGNITION SWITCH; ON OR START; HEADLAMP; 10A; 15A; HIGH; LOW; 71; 78; IPDM E/R; RELAY; (INTELLIGENT; REFER TO; POWER; PG-POWER.; MODULE; DISTRIBUTION; ENGINE; ROOM); H/LP H/LP; HI LO; +B; +IG; E7; E9; 74; 86; 72; 76; CPU; CAN-H; CAN-L; 28; 30; 27; 20; 48; 49; R/Y; R/W; BR; R/L;

# [BL-133] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2269E, text continued: TO LT-; E108; H/LAMP,; 2G; M15; 7G; DTRL; TO LAN-CAN; 39; 40; 14; BCM; (BODY; CONTROL; DATA LINK; CONNECTOR; MODULE); M8; M90; REFER TO THE FOLLOWING.; 16151413121110; JUNCTION (SMJ); -SUPER MULTIPLE; -ELECTRICAL UNITS; 23; 22; 21; 29; 19; 18; 17; 52; 51; 50; 58; 56; 55; 47; 46; 45; H.S.; 32; 31; 26; 25;
[Wiring diagram TIWT2269E, text continued: 24; GY; 60; 59; 57; 54; 53.]

# [BL-134] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2270E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-VEHSEC-05; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; BATTERY; 15A; 35; IPDM E/R; (INTELLIGENT; LG; POWER; REFER TO PG-POWER.; DISTRIBUTION; MODULE; ENGINE ROOM); E8; GND; CPU; (SIGNAL); (POWER) HORN RLY; 60; 38; 51; G/B; FUSE AND; FUSIBLE LINK BLOCK; (HORN RELAY); E21; G/R; HORN; (HIGH); (LOW); E35; E32; E36; E33; E12; B/R; B/OR; F3; F103; F151; B113;

# [BL-134] VEHICLE SECURITY (THEFT WARNING) SYSTEM › Wiring Diagram — VEHSEC — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2270E, text continued: F152; E43; B102; 37; 36; 34; 33; 52; 50; 49; 48; 47; 46; 45; E9; 44; 43; 42; 41; 40; 39; 59; 58; 57; 56; 55; 54; 53; H.S.; 23.]
