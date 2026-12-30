# [LT-156 to LT-170] ILLUMINATION — System Description — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-156 to LT-170 (LT.pdf pages 156–170), parts group 27545, Revision: 2006 November. Part 1 of 2 of the topic “ILLUMINATION”.

In this file: System Description (LT-156); CAN Communication System Description (LT-158); CAN Communication Unit (LT-158); Schematic (LT-159); Wiring Diagram — ILL — (LT-161).

# [LT-156] ILLUMINATION › System Description — 2007 350Z service manual, Lighting System

Control of the illumination lamp operation is dependent upon the position of the lighting switch (combination switch). When the lighting switch is placed in the 1ST or 2ND position, the BCM (body control module) receives input signal requesting illumination lamps to illuminate. This input signal is communicated to the IPDM E/R (intelligent power distribution module engine room) through the CAN communication lines. The CPU (central processing unit) located in the IPDM E/R controls tail lamp relay coil. This relay, when energized, directs power to illumination lamps, which then illuminate.

# [LT-156] ILLUMINATION › System Description › OUT LINE — 2007 350Z service manual, Lighting System

Power is supplied at all times
• through 10A fuse (No.71, located in IPDM E/R)
• to tail lamp relay, located in IPDM E/R, and
• to CPU located in IPDM E/R,
• through 15A fuse (No.78, located in IPDM E/R)
• to CPU located in IPDM E/R.
Power is also supplied at all times
• through 40A fusible link (letter F, located in fuse, fusible link and relay box)
• to BCM terminal 55,
• through 10A fuse [No.18, located in fuse block (J/B)]
• to BCM terminal 42,
• through 10A fuse [No.19, located in fuse block (J/B)]
• to unified meter and A/C amp. terminal 21,
• through 10A fuse [No.19, located in fuse block (J/B)]
• to combination meter terminal 24.
With ignition switch in the ON or START position, power is supplied
• to CPU located in IPDM E/R,
• through 10A fuse [No.1, located in fuse block (J/B)]
• to BCM terminal 38,

# [LT-156] ILLUMINATION › System Description › OUT LINE (continued) — 2007 350Z service manual, Lighting System

• through 10A fuse [No.12, located in fuse block (J/B)]
• to unified meter and A/C amp. terminal 22, and
• to NAVI control unit terminal 63 (With navigation system),
• through 10A fuse [No.14, located in fuse block (J/B)]
• to combination meter terminal 23.
With ignition switch in the ACC or ON position, power is supplied
• through 10A fuse [No.6, located in fuse block (J/B)]
• to BCM terminal 11.
Ground is supplied
• to BCM terminal 52
• through grounds M30 and M66,
• to IPDM E/R terminals 38 and 60
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to unified meter and A/C amp. terminals 29 and 30
• through grounds M30 and M66,
• to combination meter terminals 10, 11 and 12
• through grounds M30 and M66,

# [LT-156] ILLUMINATION › System Description › OUT LINE (continued) — 2007 350Z service manual, Lighting System

• to NAVI control unit terminal 1 (With navigation system)
• through ground B115 (With navigation system).

# [LT-157] ILLUMINATION › System Description › ILLUMINATION OPERATION BY LIGHTING SWITCH — 2007 350Z service manual, Lighting System

With the lighting switch in the 1ST or 2ND position, the BCM receives input signal requesting illumination lamps to illuminate. This input signal is communicated to the IPDM E/R through the CAN communication lines. CPU located in the IPDM E/R controls tail lamp relay coil, which, when energized, directs power
• through terminal 22 of IPDM E/R
• to NAVI control unit terminal 61 (With navigation system)
• to NAVI switch terminal 2 (With navigation system)
• to audio unit terminal 8.
• to combination switch (spiral cable) terminal 26 (with steering switch)
• to soft top switch (illumination) terminal 5 (Roadster model)
• to A/T device (A/T illumination) terminal 3 (With A/T)
• to VDC off switch (illumination) terminal 3 (With VDC)
• to TCS off switch (illumination) terminal 3 (With TCS)
• to map lamp (illumination) terminal 4 (Roadster models)
• to hazard switch (illumination) terminal 3

# [LT-157] ILLUMINATION › System Description › ILLUMINATION OPERATION BY LIGHTING SWITCH (continued) — 2007 350Z service manual, Lighting System

• to heated seat switch (driver side) (illumination) terminal 5 (With hated seat)
• to heated seat switch (passenger side) (illumination) terminal 5 (With heated seat)
• to bottle holder illumination (driver side) terminal 1
• to bottle holder illumination (passenger side) terminal 1
• to cup holder illumination terminal 1
• to luggage floor box lamp terminal 1.
Ground is supplied at all times
• to NAVI control unit terminal 1 (with navigation system)
• through ground B115,
• to NAVI switch terminal 3 (With navigation system)
• to audio unit terminal 7
• to combination switch (spiral cable) terminal 27 (with steering switch)
• to soft top switch (illumination) terminal 6 (Roadster models)
• to A/T device (A/T illumination) terminal 5 (With A/T)
• to VDC off switch (illumination) terminal 4 (With VDC)
• to TCS off switch (illumination) terminal 4 (With TCS)
• to hazard switch (illumination) terminal 4

# [LT-157] ILLUMINATION › System Description › ILLUMINATION OPERATION BY LIGHTING SWITCH (continued) — 2007 350Z service manual, Lighting System

• to heated seat switch (driver side) (illumination) terminal 6 (With heated seat)
• to heated seat switch (passenger side) (illumination) terminal 6 (With heated seat)
• to bottle holder illumination (driver side) terminal 2, and
• to bottle holder illumination (passenger side) terminal 2
• through combination meter terminal 18,
• to map lamp (illumination) terminal 1 (Roadster models)
• to cup holder illumination terminal 2
• through grounds M30 and M66,
• to luggage floor box lamp terminal 2
• through grounds B5, B6, D105 and T14 (Coupe model)
• through grounds B5, B6 and T14 (Roadster model).
With power and ground supplied, illumination lamps illuminate.

# [LT-158] ILLUMINATION › System Description › EXTERIOR LAMP BATTERY SAVER CONTROL — 2007 350Z service manual, Lighting System

When the combination switch (lighting switch) is in the 1ST or 2ND position, and the ignition switch is turned from ON or ACC to OFF, battery saver control function is activated. Under this condition, the illumination lamps remain illuminated for 5 minutes, then illumination lamps are turned off. When the lighting switch is turned from OFF to 1ST or 2ND position after illumination lamps are turned off by battery saver control, and illumination lamps illuminate again. Exterior lamp battery saver control mode can be changed by the function setting of CONSULT-III.

# [LT-158] ILLUMINATION › CAN Communication System Description — 2007 350Z service manual, Lighting System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [LT-158] ILLUMINATION › CAN Communication Unit — 2007 350Z service manual, Lighting System

Refer to LAN-48, "CAN System Specification Chart" .

# [LT-159] ILLUMINATION › Schematic — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4089E. Text read from the wiring diagram (labels only, connections are in the drawing): ): With navigation system; * : This relay is built into the IPDM E/R; WN; (Intelligent power distribution module engine room).; IGNITION SWITCH; ACC or ON; BATTERY; ON or START; FUSIBLE; FUSE; LINK; TAIL; IPDM E/R; Uo; LAMP; RELAY; Next; (INTELLIGENT; POWER; (*); page; DISTRIBUTION; MODULE; (CPU); ENGINE ROOM); A/C; CONTROLLER; 72; 80; DATA LINE; 1 11; 21 22; UNIFIED METER AND A/C AMP.; 19; 29 30; DATA LINK; CONNACTOR; To CAN system; 55; 42; 38; 11 39 40; BCM (BODY CONTROL MODULE); 52; 36 35 34 33 32 6 5 2 3 4;

# [LT-159] ILLUMINATION › Schematic (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4089E, text continued: 1 2 3 4 5 6 7 8 9 10; COMBINATION SWITCH; TRIP; ILLUMINATION; COMPUTER; TRIPLE METER; CONTROL SWITCH; SWITCH; DARKEN BRIGHTEN; ODO/TRIP; OIL; VOLT-; ILLUMI-; METER; GAUGE; PRESSURE; NATION; UNIFIED METER CONTROL UNIT (WITH ODO/TRIP METER AND A/T INDICATOR); COMBINATION METER.]

# [LT-160] ILLUMINATION › Schematic (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5767E. Text read from the wiring diagram (labels only, connections are in the drawing): : With A/T; WN; : With navigation system; RS; : Roadster models; HS; : With heated seat; WV; : With VDC system; WS; : With steering switch; WC; : With TCS; PH; ): With telephone; VT; : With VDC system or TCS; 19; 70; 12; Preceding; 63; NAVI; CONTROL; 69; 13; UNIT; DISPLAY; 22; page; : WN; 24; 61; 68; 14; SWITCH; 10; AUDIO; COMBINATION SWITCH; (SPIRAL CABLE); STEERING; (ILLUMINATION); SOFT TOP SWITCH; (ILLUMINATION) : RS; MICROPHONE;

# [LT-160] ILLUMINATION › Schematic (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5767E, text continued: TELEPHONE; : PH; A/T DEVICE; (A/T ILLUMINATION) : A; VDC OFF SWITCH (ILLUMINATION) : WV; TCS OFF SWITCH (ILLUMINATION) : WC; MAP LAMP (ILLUMINATION) : RS; HAZARD SWITCH (ILLUMINATION); HEATED SEAT SWITCH (DRIVER SIDE); (ILLUMINATION) : HS; HEATED SEAT SWITCH (PASSENGER SIDE); (ILLUMINATION) : (HS; BOTTLE HOLDER ILLUMINATION; (DRIVER SIDE); (PASSENGER SIDE); CUP HOLDER ILLUMINATION; LUGGAGE FLOOR BOX LAMP.]

# [LT-161] ILLUMINATION › Wiring Diagram — ILL — — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5768E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-01; BATTERY; IGNITION SWITCH; :DATA LINE; ON OR START; ACC OR ON; 40A; 10A; FUSE BLOCK; REFER TO PG-POWER.; 18; (J/B); M4; 1A; 15A; 12A; GY; LG; TO EC-MAIN; W/L; TO LT-ILL-05; E108; 71G; M15; NEXT PAGE; TO LAN-CAN; 55; 42; 38; 11; 39; 40; BAT; IGN; ACC; CAN-H; CAN-L; (F/L); (FUSE); BCM; COMBI; (BODY CONTROL; MODULE); OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT; SW;

# [LT-161] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5768E, text continued: INPUT; M90; GND; M91; 36; 35; 34; 33; 32; 52; W/R; W/G; G/B; Y/G; Y/R; PU/W; L/W; 10; M30; M66; COMBINATION; SWITCH; M29; REFER TO THE FOLLOWING.; 13; 12; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; UNITS.]

# [LT-162] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5769E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-02; :DATA LINE; :WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; IGNITION SWITCH; ON OR START; BATTERY; 15A; 78; 10A; 71; IPDM E/R; (INTELLIGENT; REFER TO; TAIL; DISTRIBUTION; POWER; PG-POWER.; LAMP; MODULE; RELAY; ENGINE ROOM); E8; +IG; +B; TAIL/L; RLY; E9; GND; CPU; (SIGNAL) (POWER); CAN-H; CAN-L; 60; 38; 48; 49; 22; R/L; R/LI; TO LT-ILL-10; E12; E108;

# [LT-162] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5769E, text continued: 2G; 7G; 4G; F3; M15; F103; TO LT-ILL-06; F151; B113; NT; F152; E43; B102; PRECEDING; PAGE; NEXT PAGE; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23; 21; 20; 19; 18; 17; E7; 37; 36; 35; 34; 33; 52; 51; 50; 47; 46; 45; 32; 31; 30; 29; 28; 27; 26; 25;
[Wiring diagram TKWT5769E, text continued: 24; GY; 44; 43; 4241; 40; 39; 59; 58; 57; 56; 55; 54; 53; H.S..]

# [LT-163] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2296E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-03; IGNITION SWITCH; ON OR START; BATTERY; FUSE BLOCK; :DATA LINE; 10A; (J/B); REFER TO PG-POWER.; WN; : WITH NAVIGATION SYSTEM; 12; 19; M4; 2A; 8A; Y/G; R/W; TO LT-ILL-06; NEXT PAGE; A/C; CONTROLLER; M206; VBL; ILL; 72; 80; 22; 21; IGN; BATT; UNIFIED; METER; TX; RX; AND A/C AMP.; CAN-H; CAN-L; (POWER); GND; METER); (COMB; M48; M49; 11;

# [LT-163] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2296E, text continued: 29; 30; L/OR; R/G; PRECEDING; C7; PAGE; COMBINATION; M19; 14; M66; M30; DATA LINK; CONNECTOR; UNIFIED METER CONTROL UNIT; (WITH ODO/TRIP METER; M8; AND A/T INDICATOR); REFER TO THE FOLLOWING.; 161514131211109; 1211; 10; -FUSE BLOCK-JUNCTION; 876; 2423; 20; 18; 17; 16; 1514; 13; BOX (J/B); 23; 24; 25; 26; 27; 28; 15; GY; 31; 32; 33; 34; 35;
[Wiring diagram TKWT2296E, text continued: 36; H.S.; 71727374757677787980818283848586; 878889; 90; *: THIS CONNECTOR IS NOT SHOWN IN; "HARNESS LAYOUT", PG SECTION..]

# [LT-164] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4093E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-04; PRECEDING; IR/W; PAGE; R/W; 24; NEXT PAGE; M207; M208; DARKEN; BRIGHTEN; ILLUMI-; NATION; TRIP; PUSHED; CONTROL; SWITCH; COMPUTER; COMBINATION; METER; RELEASED; M19; UNIFIED METER CONTROL UNIT; (WITH ODO/TRIP METER AND A/T INDICATOR); 10; 11; 12; M30; M66; 2423; 22; 21; 20; 19; 18; 17; 16; 15; 14; 13; 54321; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [LT-165] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT1830E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-05; IGNITION SWITCH; ON OR START; WN:WITH NAVIGATION SYSTEM; FUSE BLOCK; REFER TO PG-POWER.; 10A; 14; (J/B); M4; 5A; G/Y; TO LT-ILL-01; ILG; OWN; NEXT PAGE; ILGI; MTO LT-ILL-07; LG; 23; PAGE; PRECEDING; OIL; TRIP; COMPUTER; SURE; PRES-; METER; VOLT-; TRIPLE; ILLUMI-; GAUGE; NATION; M44; ODO/TRIP; COMBINATION; M19; 12; 11; OR; UNIFIED METER CONTROL UNIT; (WITH ODO/TRIP METER AND A/T INDICATOR); 18; 19; R/Y;
[Wiring diagram TKWT1830E, text continued: REFER TO THE FOLLOWING.; 121110; -FUSE BLOCK-JUNCTION; 242322212019; 1716; 15; 1413; 1110; BOX (J/B).]

# [LT-166] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5596E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-06; WN; : WITH NAVIGATION SYSTEM; NEXT; TO LT-ILL-02; R/L; PAGE; DISPLAY; UNIT; BUS; M35; TO LT-ILL-03; Y/G; ACC; BUS+; BUS-; SHIELD; GND; 19; 13; 12; 14; 22; 24; LG; PRECEDING; ILG; 18M; M73; 17M; 16M; 25M; 24M; 26M; B101; M30; M66; SB; PU; 63; 61; 69; 70; 68; IGN;

# [LT-166] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5596E, text continued: ILL; NAVI; ILL+; CONTROL UNIT; SWITCH; B104; B105; M37; ILL-; R/Y; B115; IR/Y; R/YI; REFER TO THE FOLLOWING.; 20; 18; 16; 10; -SUPER MULTIPLE; 23; 21; 17; 15; 11; GY; JUNCTION (SMJ); 40; 38; 36; 34; 32; 30; 28; 26; 72; 66; 64; 62; 60; 58; 56; 54; 52; 50; 48;
[Wiring diagram TKWT5596E, text continued: 46; 44; 42; 39; 37; 35; 33; 31; 29; 27; 25; 67; 65; 59; 57; 55; 53; 51; 49; 47; 45; 43; 41.]

# [LT-167] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4095E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-07; WS; :WITH STEERING SWITCH; LG; RS; : ROADSTER MODELS; TO LT-ILL-05; PRECEDING; NEXT; PAGE; R/L; 10; ACC; LIGHTING; AUDIO; RESISTOR; SWITCH; UNIT; M97; SOFT TOP; M40; (ILLUMINATION); CONTROL; ILLUMI; M14; R/B; R/Y; STEERING; 18; 21; COMBINATION; (SPIRAL CABLE); M23; M203; 26; 27; IR/Y; 25; 24; 16; 34; 33; 32; 31; 2120191817161514;
[Wiring diagram TKWT4095E, text continued: GY; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [LT-168] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5771E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-08; : WITH A/T; RS; : ROADSTER MODELS; : WITH VDC SYSTEM OR TCS; WV; :WITH VDC SYSTEM; TS; : WITH TCS WITHOUT VDC SYSTEM; PH; : WITH TELEPHONE; PRECEDING; NEXT; PAGE; R/L; M43; 12; L/Y; R57; A/T; DEVICE; (A/T; ILLUMINATION); M47; MAP LAMP; (ILLUMINATION); R53; R/Y; LY; VDC OFF; ILL ON; TELEPHONE; SWITCH; SIGNAL; MICROPHONE; HAZARD; R58; M9; TCS OFF; M98; M30; M66; VT; R/YI; 10;
[Wiring diagram TKWT5771E, text continued: 11; GY.]

# [LT-169] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4097E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-09; HS; :WITH HEATED SEAT; PRECEDING; R/L; R/LOR/L; PAGE; LG; M52; M99; M11; M74; 19K; 19L; M151; LG/B; M157; D1; D31; HEATED; BOTTLE; SEAT; HOLDER; CUP HOLDER; SWITCH; (PASSENGER; ILLUMINATION; (DRIVER SIDE); SIDE); M152; (ILLUMINATION); D14; D42; M154; M155; R/Y; B/R; W/R; 18K; 18L; 12; R/Y ■C; ■ R/Y; M30; M66;
[Wiring diagram TKWT4097E, text continued: REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 10; 11; JUNCTION (SMJ); BR; GY.]

# [LT-170] ILLUMINATION › Wiring Diagram — ILL — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5772E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-ILL-10; CP; : COUPE MODELS; RS; : ROADSTER MODELS; *1; R:; TO LT-ILL-02; R/L; G:; *2; B:; B/W :; E106; 11; B2; IR/LI; TO LT-TAIL/L; LUGGAGE; FLOOR; BOX LAMP; B41; B/W; D102; B39; B43; T1; B61; T23; D105; B6; B5; T14; 10; 14; 12; 13; 15; 16; 17; 18; GY.]
