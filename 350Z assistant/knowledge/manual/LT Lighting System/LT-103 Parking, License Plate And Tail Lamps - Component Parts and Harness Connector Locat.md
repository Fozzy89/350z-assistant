# [LT-103 to LT-111] PARKING, LICENSE PLATE AND TAIL LAMPS — Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-103 to LT-111 (LT.pdf pages 103–111), parts group 26550, Revision: 2006 November. Part 1 of 3 of the topic “PARKING, LICENSE PLATE AND TAIL LAMPS”.

In this file: Component Parts and Harness Connector Location (LT-103); System Description (LT-103); CAN Communication System Description (LT-105); CAN Communication Unit (LT-105); Schematic (LT-106); Wiring Diagram — TAIL/L — (LT-107).

# [LT-103] PARKING, LICENSE PLATE AND TAIL LAMPS › Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System

[Figure PKIC4855E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: View with battery removed; View with dash side LH removed; IPDM E/R; Fuse block(J/B); E8; /opener handle; Hood; E9; BCM(Body; control module); Data link; connector; Fuse, fusible link and relay box; M90; M91; M8; Combination switch; (Lighting switch)M29; (Wiper switch)M29; 10A; 15A; fuse layout; Fuse block (J/B); IPDM E/R fuse layout; 40A; 31323334; 35363738; Front.]

Everyday words: tail light out, license plate light, side marker.

# [LT-103] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description — 2007 350Z service manual, Lighting System

Control of parking, license plate, side maker and tail lamps operation is dependent upon the position of lighting switch (combination switch). When the lighting switch is in the 1ST position, the BCM (body control module) receives input signal requesting the parking, license plate, side marker and tail lamps to illuminate. This input signal is communicated to the IPDM E/R (intelligent power distribution module engine room) through CAN communication. The CPU (central processing unit) located in the IPDM E/R controls the tail lamp relay coil and daytime light relay*  coil. These relay, when energized, directs power to parking, license plate, side marker and tail lamps, which then illuminate.
**NOTE:**
Daytime light relay*: Canada models

Everyday words: tail light out, license plate light, side marker.

# [LT-103] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description › OUTLINE — 2007 350Z service manual, Lighting System

Power is supplied at all times
• through 10A fuse (No.71, located in IPDM E/R)
• to tail lamp relay, located in IPDM E/R, and
• to CPU located in IPDM E/R,
• through 15A fuse (No.78, located in IPDM E/R)
• to CPU located in IPDM E/R,
• through 40A fusible link (letter F, located in fuse, fusible link and relay box)
• to BCM terminal 55,
• through 10A fuse [No.18, located in fuse block (J/B)]

Everyday words: tail light out, license plate light, side marker.

# [LT-104] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description › OUTLINE (continued) — 2007 350Z service manual, Lighting System

• to BCM terminal 42.
With ignition switch in ON or START position, power is supplied
• to CPU located in IPDM E/R,
• through 10A fuse [No.1, located in fuse block (J/B)]
• to BCM terminal 38.
With ignition switch in ACC or ON position, power is supplied
• through 10A fuse [No. 6, located in fuse block (J/B)]
• to BCM terminal 11.
Ground is supplied
• to BCM terminal 52
• through grounds M30 and M66,
• to IPDM E/R terminals 38 and 60
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).

# [LT-104] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description › OPERATION BY LIGHTING SWITCH — 2007 350Z service manual, Lighting System

With the lighting switch in the 1ST or 2ND position, the BCM receives input signal requesting the parking, license plate, side marker and tail lamps to illuminate. This input is communicated to the IPDM E/R through the CAN communication lines. The CPU located in the IPDM E/R controls the tail lamp relay coil and daytime light relay*  coil. These relay, when energized, directs power to parking, license plate, side marker and tail lamps, which when energized, directs power
• through IPDM E/R terminal 22 (USA models)
• through daytime light relay terminal 5 (Canada models)
• to front combination lamp LH terminals 6
• to front combination lamp RH terminals 6
• to rear combination lamp LH terminals 2
• to rear combination lamp RH terminals 2
• to license plate lamp LH terminal 2, and
• to license plate lamp RH terminal 2.
Ground is supplied at all times
• to front combination lamp LH terminal 8, and
• to front combination lamp RH terminal 8
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)

Everyday words: tail light out, license plate light, side marker.

# [LT-104] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description › OPERATION BY LIGHTING SWITCH (continued) — 2007 350Z service manual, Lighting System

• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to rear combination lamp LH terminals 3
• to rear combination lamp RH terminals 3
• to license plate lamp LH terminal 1, and
• to license plate lamp RH terminal 1
• through grounds B5, B6, D105 and T14 (Coupe models)
• through grounds B5, B6 and T14 (Roadster models).
With power and ground supplied, parking, license plate side marker and tail lamps illuminate.
**NOTE:**
Daytime light relay*: Canada models

# [LT-104] PARKING, LICENSE PLATE AND TAIL LAMPS › System Description › COMBINATION SWITCH READING FUNCTION — 2007 350Z service manual, Lighting System

Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" .
**EXTERIOR LAMP BATTERY SAVER CONTROL**
When the combination switch (lighting switch) is in the 2ND position (ON), and the ignition switch is turned from ON or ACC to OFF, the battery saver control function is activated. Under this condition, the parking, license, side marker and tail lamps remain illuminated for 5 minutes, then the headlamps are turned off. Exterior lamp battery saver control mode can be changed by the function setting of CONSULT-III.

Everyday words: tail light out, license plate light, side marker.

# [LT-105] PARKING, LICENSE PLATE AND TAIL LAMPS › CAN Communication System Description — 2007 350Z service manual, Lighting System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: tail light out, license plate light, side marker.

# [LT-105] PARKING, LICENSE PLATE AND TAIL LAMPS › CAN Communication Unit — 2007 350Z service manual, Lighting System

Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: tail light out, license plate light, side marker.

# [LT-106] PARKING, LICENSE PLATE AND TAIL LAMPS › Schematic — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4043E. Text read from the wiring diagram (labels only, connections are in the drawing): (Intelligent power distribution module engine room).; 52; LICENSE; PLATE; LAMP RH; * : This relay is built into the IPDM E/R; COMBINATION SWITCH; ICENSE; LAMP LH; 32; : For Canada; 33; COMBINATION; BODY SIDE); : For U.S.A.; 34; REAR; 35; 36; MARKER; SIDE; IGNITION SWITCH; TAIL; ACC or ON; FUSE; BCM (BODY CONTROL MODULE); (BODY SIDE); FUSIBLE; LINK; 42; 38; ENGINE ROOM); To illumination system; FRONT; (INTELLIGENT; RIBUTION; To CAN system; IPDM E/R; POWER; OR; DISTF; (CPU); ON or START; NECT; DATA;
[Wiring diagram TKWT4043E, text continued: PARKING; DATA LINE; TAIL LAMP; RELAY; 40; 39; BATTERY; LAY.]

Everyday words: tail light out, license plate light, side marker.

# [LT-107] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5760E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TAIL/L-01; :DATA LINE; BATTERY; IGNITION SWITCH; ON OR START; ACC OR ON; 10A; FUSE BLOCK; REFER TO PG-POWER.; 40A; 18; (J/B); M4; 1A; 15A; 12A; GY; LG; ■ G; TO EC-MAIN; W/L; NEXT PAGE; E108; 71G; M15; TO LAN-CAN; 55; 42; 38; 11; 39; 40; BAT; IGN; ACC; CAN-H; CAN-L; BCM; (F/L); (FUSE); (BODY CONTROL; COMBI; SW; MODULE); OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT;

Everyday words: tail light out, license plate light, side marker.

# [LT-107] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5760E, text continued: INPUT; M90; M91; GND; 36; 35; 34; 33; 32; 52; W/R; W/G; G/B; Y/G; Y/R; PU/W; L/W; 10; SWITCH; COMBINATION; M29; M30; M66; REFER TO THE FOLLOWING.; 13; 12; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; UNITS.]

# [LT-108] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5761E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TAIL/L-02; : DATA LINE; : FOR U.S.A.; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; IGNITION SWITCH; BATTERY; ON OR START; 15A; 10A; 78; 71; IPDM E/R; (INTELLIGENT; REFER TO; POWER; DISTRIBUTION; PG-POWER.; TAIL; LAMP; MODULE; RELAY; ENGINE ROOM); E8; +IG; +B; TAIL/L; RLY; E9; GND; CPU; CAN-H; CAN-L; (SIGNAL) (POWER); 48; 49; 60; 38; 22; ■ R; IR; TO LT-ILL; 2G;

# [LT-108] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5761E, text continued: E108; 7G; M15; R/L; PRE-; NEXT PAGE; CEDING; PAGE; E12; F3; F103; F151; B113; 14; DATA LINK; CONNECTOR; E17; E43; F152; M8; B102; REFER TO THE FOLLOWING.; 16151413121110; JUNCTION (SMJ); -SUPER MULTIPLE; 23; 21; 20; 19; 18; 17; 37; 36; 35; 34; 33; 52; 51; 50; 47; 46; 45; 32; 31; 30;
[Wiring diagram TKWT5761E, text continued: 29; 28; 27; 26; 25; 24; E7; 44; 43; 42; 41; 40; 39; 59; 58; 57; 56; 55; 54; 53; H.S.; GY.]

# [LT-109] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5762E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TAIL/L-03; : FOR U.S.A.; BATTERY; : FOR CANADA; REFER TO PG-POWER.; CP; : COUPE MODELS; 10A; RS; : ROADSTER MODELS; 33; R/L; NEXT PAGE; TO LT-TAIL/L-05; 29; T2; DAYTIME; B44; LIGHT; RELAY; 11; B2; E106; R/Y; PRE-; PAGE; CEDING; R/L■; IR/L; R/B; 55; FRONT; SIDE; NATION; COMBI-; IPDM E/R; PARKING; MARKER; LAMP LH; LAMP RH; (INTELLIGENT; E40; E24; DTRL; POWER;

# [LT-109] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5762E, text continued: DISTRIBUTION; RLY; CPU; MODULE; ENGINE ROOM); E9; 52; 51; 50; 49; 48; 47; 46; 45; 12; 10; 60; 59; 58; 57; 56; 54; 53; H.S.; E20; 13; 14; 15; 16; 17; 18; GY; 1718; 19; 20; 22; 23; 28; 21; 24; 25; 26; 27; 30; 31;
[Wiring diagram TKWT5762E, text continued: 32.]

# [LT-110] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4047E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TAIL/L-04; : COUPE MODELS; CP; PRECEDING; R/L; PAGE; T15; T101; REAR; COMBINATION; TAIL; MARKER; SIDE; LAMP LH; (BODY SIDE); LAMP RH; T9; LICENSE; PLATE; LAMP; LH; RH; T102; T104; D102; B39; B43; T1; D105; B6; B5; T14; T17; GY; BR.]

# [LT-111] PARKING, LICENSE PLATE AND TAIL LAMPS › Wiring Diagram — TAIL/L — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4048E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-TAIL/L-05; RS; : ROADSTER MODELS; TO LT-; TAIL/L-03; R/L; T15; T101; REAR; COMBINATION; TAIL; MARKER; SIDE; LAMP LH; (BODY SIDE); LAMP RH; T9; LICENSE; PLATE; LAMP; LH; RH; T102; T104; B61; T23; B6; B5; T14; 10; 1112; 13; 14; 15; 16; T17; GY; BR.]
