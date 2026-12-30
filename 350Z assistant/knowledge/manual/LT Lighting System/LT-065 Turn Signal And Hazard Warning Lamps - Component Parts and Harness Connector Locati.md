# [LT-65 to LT-76] TURN SIGNAL AND HAZARD WARNING LAMPS — Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-65 to LT-76 (LT.pdf pages 65–76), parts group 26120, Revision: 2006 November. Part 1 of 3 of the topic “TURN SIGNAL AND HAZARD WARNING LAMPS”.

In this file: Component Parts and Harness Connector Location (LT-65); System Description (LT-65); CAN Communication System Description (LT-67); CAN Communication Unit (LT-67); Schematic (LT-68); Wiring Diagram — TURN — (LT-69).

# [LT-65] TURN SIGNAL AND HAZARD WARNING LAMPS › Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System

[Figure PKIC4853E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: View with dash side LH removed; (Lighting switch); Combination switch; Fuse block(J/B); M29; (Wiper şwitch); /opener handle; BCM(Body; Data link; control module); connector; M90; M91; M8; Combination meter; M19; View with battery removed; Hazard switch; M98; Unified meter and A/C amp.; M48; M49; Fuse, fusible link and relay box; 10A; 40A; 31323334; 35363738; 10A 10A; Fuse block (J/B); fuse layout; Front.]

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-65] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › TURN SIGNAL OPERATION — 2007 350Z service manual, Lighting System

When the ignition switch is in ON or START position, power is supplied
• through 10A fuse [No.1, located in fuse block (J/B)]
• to BCM (body control module) terminal 38,
• through 10A fuse [No.12, located in fuse block (J/B)]
• to unified meter and A/C amp. terminal 22,
• through 10A fuse [No.14, located in fuse block (J/B)]
• to combination meter terminal 23.
Ground is supplied
• to BCM terminal 52
• to unified meter and A/C amp. terminals 29 and 30, and
• to combination meter terminals 10, 11 and 12
• through grounds M30 and M66.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-65] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › LH Turn Signal Lamp — 2007 350Z service manual, Lighting System

When the turn signal switch is moved to the left position, the BCM receives left turn signal by combination switch reading function (Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" ). Power is supplied
• through BCM terminal 45
• to front combination lamp LH terminal 2

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-66] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › LH Turn Signal Lamp (continued) — 2007 350Z service manual, Lighting System

• to rear combination lamp LH terminal 2.
Ground is supplied
• to front combination lamp LH terminal 8
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to rear combination lamp LH terminal 4
• through grounds B5, B6, D105 and T14 (Coupe models)
• through grounds B5, B6 and T14 (Roadster models).
The BCM also supplies ground to unified meter and A/C amp. terminals 1and 11 through the CAN communication lines. This input signal is processed by the unified meter control unit in the combination meter through unified meter and A/C amp., which in turn supplies ground to left turn signal indicator lamp. With the power and ground supplied, BCM controls the flashing of LH turn signal lamps.

# [LT-66] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › RH Turn Signal Lamp — 2007 350Z service manual, Lighting System

When the turn signal switch is moved to the right position, the BCM receives right turn signal by combination switch reading function (Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" ). Power is supplied
• through BCM terminal 46
• to front combination lamp RH terminal 2
• to rear combination lamp RH terminal 2.
Ground is supplied
• to front combination lamp RH terminal 8
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to rear combination lamp RH terminal 4
• through grounds B5, B6, D105 and T14 (Coupe models)
• through grounds B5, B6 and T14 (Roadster models).

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-66] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › RH Turn Signal Lamp (continued) — 2007 350Z service manual, Lighting System

The BCM also supplies ground to unified meter and A/C amp. terminals 1 and 11 through CAN communication lines. This input signal is processed by unified meter control unit in combination meter through unified meter and A/C amp., which in turn supplies ground to the right turn signal indicator lamp. With power and ground supplied, BCM controls the flashing of RH turn signal lamps.
**HAZARD WARNING LAMP OPERATION**
Power is supplied at all times
• through 40A fusible link (letter F, located in fuse, fusible link and relay box)
• to BCM terminal 55,
• through 10A fuse [No. 18, located in fuse block (J/B)]
• to BCM terminal 42,
• through 10A fuse [No. 19, located in fuse block (J/B)]
• to combination meter terminal 24, and
• to unified meter and A/C amp. terminal 21.
Ground is supplied
• to BCM terminals 52
• to unified meter and A/C amp. terminals 29 and 30, and
• to combination meter terminals 10, 11 and 12
• through grounds M30 and M66.

# [LT-66] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › HAZARD WARNING LAMP OPERATION (continued) — 2007 350Z service manual, Lighting System

When the hazard switch is depressed, power is supplied
• through BCM terminal 29
• to hazard lamp switch terminal 2.
Ground is supplied
• through hazard lamp switch terminal 1
• to grounds M30 and M66.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-67] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › HAZARD WARNING LAMP OPERATION (continued) — 2007 350Z service manual, Lighting System

The BCM then supplies power
• through BCM terminal 45
• to front combination lamp LH terminal 2
• to rear combination lamp LH terminal 2,
• through BCM terminal 46
• to front combination lamp RH terminal 2
• to rear combination lamp RH terminal 2.
Ground is supplied
• to front combination lamp LH terminal 8, and
• to front combination lamp RH terminal 8
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to rear combination lamp LH terminal 4, and
• to rear combination lamp RH terminal 4
• through grounds B5, B6, D105 and T14 (Coupe models)
• through grounds B5, B6 and T14 (Roadster models).

# [LT-67] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › HAZARD WARNING LAMP OPERATION (continued) — 2007 350Z service manual, Lighting System

The BCM also supplies input to unified meter and A/C amp. terminals 1 and 11 through the CAN communication lines. This input signal is processed by the unified meter control unit in the combination meter through the unified meter and A/C amp., which in turn supplies ground to the left and right turn signal indicator lamps. With the power and ground supplied, BCM controls the flashing of hazard warning lamps.
**REMOTE KEYLESS ENTRY SYSTEM OPERATION**
Refer to BL-59, "REMOTE KEYLESS ENTRY SYSTEM" .

# [LT-67] TURN SIGNAL AND HAZARD WARNING LAMPS › System Description › COMBINATION SWITCH READING FUNCTION — 2007 350Z service manual, Lighting System

Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" .

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-67] TURN SIGNAL AND HAZARD WARNING LAMPS › CAN Communication System Description — 2007 350Z service manual, Lighting System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-67] TURN SIGNAL AND HAZARD WARNING LAMPS › CAN Communication Unit — 2007 350Z service manual, Lighting System

Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-68] TURN SIGNAL AND HAZARD WARNING LAMPS › Schematic — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2278E. Text read from the wiring diagram (labels only, connections are in the drawing): 10; 52; COMBINATION SWITCH; 36 35 34 33 32; COMBINATION; (BUMPER SIDE); (TURN SIGNAL); LAPRH; IGNITION SWITCH; REAR; FUSE; ACC or ON; LAMP RH; 42; FRONT; FUSIBLE; 46; BCM (BODY CONTROL MODULE); 38; COMBINATIONION; LAMP LH; KEYLESS; RECEIVER; METER; REMOTE; ENTRY; BUZZER; COMBINATIONN; 18; 20; 本本; 19; UNIFIED METER CONTROL UNIT; 45; TURN; To CAN system; To illumination system; HAZARD; SWITCH; ILLUMINATION; DATA LINE; UNIFIED METER AND A/C AMP.; 40; ON or START; 39;
[Wiring diagram TKWT2278E, text continued: 29; CONNECTOR; DATA LINK; BATTERY; 29 30.]

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-69] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5751E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TURN-01; BATTERY; IGNITION SWITCH; ON OR START; ACC OR ON; 40A; 10A; FUSE BLOCK; (J/B); REFER TO PG-POWER.; 18; M4; 1A; 15A; 12A; GY; LG; IG; TO EC-MAIN; W/L; R/L; TO LT-ILL; G/R; ON; OFF; HAZARD; SWITCH; ILLUMINATION; M98; E108; 71G; M15; R/Y; M66; M30; 55; 42; 38; 11; 29; BAT; IGN; ACC; (F/L); (FUSE);

Everyday words: blinker fast flashing, blinker not working, hazards.

# [LT-69] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5751E, text continued: SW; BCM; COMBI; (BODY CONTROL; MODULE); OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT; M90; M91; INPUT; 36; 35; 34; 33; 32; W/R; W/G; G/B; Y/G; Y/R; PU/W; L/W; 10; COMBINATION; M29; REFER TO THE FOLLOWING.; 13; 12; 21; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; UNITS.]

# [LT-70] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5752E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TURN-02; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTEM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; BCM; (BODY; FLASHER; MODULE); CONTROL; OUTPUT; GND; (LEFT); M91; 52; 45; G/W; M15; M12; 41G; 74J; E108; B1; B43; G/B; T1; REAR; FRONT; COMBINATION; LAMP LH; (BUMPER; (TURN; SIDE); SIGNAL); E40; T10; NEXT PAGE; BI; E12; F3; F103; F151; B113; M30;
[Wiring diagram TKWT5752E, text continued: M66; E43; E17; F152; B102; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; GY; -ELECTRICAL UNITS.]

# [LT-71] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4032E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TURN-03; :DATA LINE; TO LAN-CAN; NEXT PAGE; 39; 40; CAN-H; CAN-L; BCM; (BODY; KEYLESS; CONTROL; TUNER; SENSOR; FLASHER; OUTPUT; MODULE); POWER; SUPPLY; SIGNAL; GND; (RIGHT); M90; M91; 19; 20; 18; 46; PU/W; 40G; M15; 73J; M12; E108; B1; B43; T1; FRONT; REAR; REMOTE; COMBINATION; LAMP RH; (TURN; (BUMPER; ENTRY;
[Wiring diagram TKWT4032E, text continued: RECEIVER; SIGNAL); SIDE); M78; E24; T18; PAGE; PRECEDING; B39; D102; B5; B6; D105; REFER TO THE FOLLOWING.; 32; -SUPER MULTIPLE; GY; JUNCTION (SMJ); M9; -ELECTRICAL; UNITS.]

# [LT-72] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2281E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TURN-04; : DATA LINE; IGNITION SWITCH; BATTERY; ON OR START; (J/B); FUSE BLOCK; REFER TO; PG-POWER.; 10A; 12; M4; 19; 14; 8A; 2A; 5A; R/W; Y/G; G/Y; 24; 23; TURN; RH; LH; METER; COMBINATION; BUZZER; M19; UNIFIED METER CONTROL UNIT; 22; 21; 10; 11; L/OR; R/G; BATT; IGN; TX; RX; UNIFIED; METER); (COMB; METER AND; GND;

# [LT-72] TURN SIGNAL AND HAZARD WARNING LAMPS › Wiring Diagram — TURN — › COUPE MODELS (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2281E, text continued: A/C AMP.; CAN-H; CAN-L; (POWER); M48; M49; 29; 30; PRECEDING; PAGE; DATA LINK; CONNECTOR; M8; M66; M30; REFER TO THE FOLLOWING.; 161514131211109; 121110; -FUSE BLOCK-JUNCTION; 242322; 20; 18; 17; 16; 1514; 13; BOX (J/B); 25; 26; 27; 28; 15; GY; 31; 32; 33; 34; 35; 36; H.S..]

