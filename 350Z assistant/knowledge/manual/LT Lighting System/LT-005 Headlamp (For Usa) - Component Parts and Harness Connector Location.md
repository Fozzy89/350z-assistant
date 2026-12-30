# [LT-5 to LT-12] HEADLAMP (FOR USA) — Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-5 to LT-12 (LT.pdf pages 5–12), parts group 26010, Revision: 2006 November. Part 1 of 5 of the topic “HEADLAMP (FOR USA)”.

In this file: Component Parts and Harness Connector Location (LT-5); System Description (LT-5); CAN Communication System Description (LT-7); CAN Communication Unit (LT-7); Schematic (LT-8); Wiring Diagram — H/LAMP — (LT-9).

# [LT-5] HEADLAMP (FOR USA) › Component Parts and Harness Connector Location — 2007 350Z service manual, Lighting System

[Figure SKIB7542E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: View with battery removed; View with dash side LH removed; IPDM E/R; Fuse block(J/B); E8; /opener handle; E9; BCM(Body; control module); Data link; connector; Fuse, fusible link and relay box; 060; M91; M8; Combination switch; (Lighting switch)M29; (Wiper switch)M29; 10A; 15A; -15A; Unified meter and A/C amp.; M48; Combination meter; M19; IPDM E/R fuse layout; 40A; 31323334; 35363738; 10A 10A; Fuse block (J/B); fuse layout; Front; fuse íayout.]

Everyday words: headlight, HID ballast, high beams.

# [LT-5] HEADLAMP (FOR USA) › System Description — 2007 350Z service manual, Lighting System

Control of the headlamp system operation is dependent upon the position of the combination switch (lighting switch). When the lighting switch is placed in the 2ND position, the BCM (body control module) receives input signal requesting the headlamps (and tail lamps) illuminate. This input signal is communicated to the IPDM E/ R (intelligent power distribution module engine room) through the CAN communication lines. The CPU (central processing unit) of the IPDM E/R controls the headlamp high and headlamp low relay coils. These relays, when energized, direct power to the respective headlamps, which then illuminate.

Everyday words: headlight, HID ballast, high beams.

# [LT-5] HEADLAMP (FOR USA) › System Description › OUTLINE — 2007 350Z service manual, Lighting System

Power is supplied at all times
• to headlamp high relay, located in IPDM E/R and
• to headlamp low relay, located in IPDM E/R, from battery directly,
• through 40A fusible link [letter F, located in fuse, fusible link and relay box]
• to BCM terminal 55,
• through 10A fuse [No.18, located in fuse block (J/B)]
• to BCM terminal 42,
• through 15A fuse [No.78 located in IPDM E/R]
• to CPU located in IPDM E/R,
• through 10A fuse [No.71,located in IPDM E/R]
• to CPU located in IPDM E/R,
• through 10A fuse [No.19, located in fuse block (J/B)]

Everyday words: headlight, HID ballast, high beams.

# [LT-6] HEADLAMP (FOR USA) › System Description › OUTLINE (continued) — 2007 350Z service manual, Lighting System

• to combination meter terminal 24.
With ignition switch in ON or START position, power is supplied
• to CPU located in IPDM E/R,
• through 10A fuse [No. 1, located in fuse block (J/B)]
• to BCM terminal 38,
• through 10A fuse [No.14, located in fuse block (J/B)]
• to combination meter terminal 23.
With ignition switch in ACC or ON position, power is supplied
• through 10A fuse [No. 6, located in fuse block (J/B)]
• to BCM terminal 11.
Ground is supplied
• to BCM terminal 52
• through grounds M30 and M66,
• to IPDM E/R terminals 38 and 60
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone),
• to combination meter terminals 10, 11 and 12
• through grounds M30 and M66.

# [LT-6] HEADLAMP (FOR USA) › System Description › HEADLAMP OPERATION › Low Beam Operation — 2007 350Z service manual, Lighting System

With the lighting switch in 2ND position, the BCM receives input signal from combination switch reading function (Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" ) the headlamp to illuminate. This input signal is communicated to the IPDM E/R through the CAN communication lines. The CPU located in the IPDM E/R controls the headlamp low relay coil, which when energized, supplies power,
• through 15A fuse [No. 76, located in IPDM E/R]
• through IPDM E/R terminal 20
• to front combination lamp RH terminal 7,
• through 15A fuse [No. 86, located in IPDM E/R]
• through IPDM E/R terminal 30
• to front combination lamp LH terminal 7.
Ground is supplied
• to front combination lamp RH terminal 4, and
• to front combination lamp LH terminal 4
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

# [LT-6] HEADLAMP (FOR USA) › System Description › HEADLAMP OPERATION › Low Beam Operation (continued) — 2007 350Z service manual, Lighting System

With power and ground supplied, low beam headlamps illuminate.
**High Beam Operation/Flash-to-Pass Operation**
With the lighting switch in 2ND position and placed in HIGH or PASS position, the BCM receives input signal requesting headlamp high beams to illuminate. High beam request signal and low beam request signal is communicated to the IPDM E/R through CAN communication. The CPU located in the IPDM E/R controls headlamp high relay and headlamp low relay turned ON, which when energized, supplies power,
• through 15A fuse [No. 76, located in IPDM E/R]
• through IPDM E/R terminal 20
• to front combination lamp RH terminal 7,
• through 15A fuse [No. 86, located in IPDM E/R]
• through IPDM E/R terminal 30
• to front combination lamp LH terminal 7,
• through 10A fuse [No. 72, located in IPDM E/R]
• through IPDM E/R terminal 27

# [LT-7] HEADLAMP (FOR USA) › System Description › HEADLAMP OPERATION › High Beam Operation/Flash-to-Pass Operation (continued) — 2007 350Z service manual, Lighting System

• to front combination lamp RH terminal 3,
• through 10A fuse [No. 74, located in IPDM E/R]
• through IPDM E/R terminal 28
• to front combination lamp LH terminal 3.
Ground is supplied
• to front combination lamp RH terminals 4, and
• to front combination lamp LH terminals 4,
• through grounds E17, E43 and B102 (with VDC system, navigation system or telephone)
• through grounds E17, E43 and F152 (without VDC system, navigation system and telephone).
With the power and ground supplied, headlamp bulbs illuminate. High beam solenoids move the bulb shades in the front combination lamps, and the bulb shades change to high beam position. Unified meter and A/C amp. receives signal from BCM through CAN communication lines, and then combination meter indicator illuminates high beam.

Everyday words: headlight, HID ballast, high beams.

# [LT-7] HEADLAMP (FOR USA) › System Description › COMBINATION SWITCH READING FUNCTION — 2007 350Z service manual, Lighting System

Refer to BCS-3, "COMBINATION SWITCH READING FUNCTION" .
**EXTERIOR LAMP BATTERY SAVER CONTROL**
When the combination switch (lighting switch) is in the 2ND position (ON), and the ignition switch is turned from ON or ACC to OFF, the battery saver control function is activated. Under this condition, the headlamps remain illuminated for 5 minutes, then the headlamps are turned off. Exterior lamp battery saver control mode can be changed by the function setting of CONSULT-III.

Everyday words: headlight, HID ballast, high beams.

# [LT-7] HEADLAMP (FOR USA) › System Description › REMOTE KEYLESS ENTRY SYSTEM OPERATION — 2007 350Z service manual, Lighting System

Refer to BL-59, "REMOTE KEYLESS ENTRY SYSTEM" .
**VEHICLE SECURITY SYSTEM**
The vehicle security system will flash the high beams if the system is triggered. Refer to BL-125, "VEHICLE SECURITY (THEFT WARNING) SYSTEM" .
**XENON HEADLAMP**
Xenon type lamps are used for headlamps. Xenon bulbs do not use a filament. Instead, they produce light when a high voltage current is passed between two tungsten electrodes through a mixture of xenon (an inert gas) and certain other metal halides. In addition to strong lighting power, electronic control of the power supply gives the headlamps stable quality and tone color. Followings are some advantages of the xenon type headlamp.
• The light produced by the headlamps is white color similar to sunlight that is easy to the eyes.
• Light output is nearly double that of halogen headlamps, affording increased area of illumination.
• Counter-reflected luminance increases and the contrast enhances on the wet road in the rain. That makes visibility go up more than the increase of the light volume.

Everyday words: headlight, HID ballast, high beams.

# [LT-7] HEADLAMP (FOR USA) › System Description › XENON HEADLAMP (continued) — 2007 350Z service manual, Lighting System

• Power consumption is approximately 25 percent less than halogen headlamps, reducing battery load.

Everyday words: headlight, HID ballast, high beams.

# [LT-7] HEADLAMP (FOR USA) › CAN Communication System Description — 2007 350Z service manual, Lighting System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: headlight, HID ballast, high beams.

# [LT-7] HEADLAMP (FOR USA) › CAN Communication Unit — 2007 350Z service manual, Lighting System

Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: headlight, HID ballast, high beams.

# [LT-8] HEADLAMP (FOR USA) › Schematic — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT4058E. Text read from the wiring diagram (labels only, connections are in the drawing): COMBINATION; (Intelligent power distribution module engine room).; LAMP RH; LLIGENT POWER; BUTION MODULE; FRONT; FUSE; ENGINE ROOM); HEADLAMP; HIGH AND; * : This relay is built into the IPDM E/R; IPDM E/R; ISTRIBU; LOW; HID; CONT; HIGH BEAM; SOLENOID; HIGH; LAMP LH; RELAY (*); OW; CONNECTOR; DATA LINK; DATA LINE; METER; RECEIVER; REMOTE; KEYLESS; IGNITION SWITCH; ON or START; ENTF; UNIFIED METER CONTROL UNIT; UNIFIED METER; AND A/C AMP.; 18; 19; 40; 39; 20; BEAM; To CAN system; BCM (BODY CONTROL MODULE); 10; COMBINATION SWITCH;
[Wiring diagram TKWT4058E, text continued: 42; FUSIBLE; BATTERY; LINK; 36 35 34 33 32; 38; ACC or ON; 52.]

Everyday words: headlight, HID ballast, high beams.

# [LT-9] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5744E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-H/LAMP-01; BATTERY; IGNITION SWITCH; ON OR START; ACC OR ON; 10A; FUSE BLOCK; REFER TO PG-POWER.; 40A; 18; (J/B); M4; 1A; 15A; 12A; GY; LG; ■G; IG; TO EC-MAIN; W/L; REMOTE; E108; KEYLESS; 71G; M15; ENTRY; RECEIVER; M78; 55; 42; 38; 11; 19; 20; BAT; IGN; ACC; KEYLESS TUNER; SENSOR; BCM; (F/L); (FUSE); POWER SUPPLY; TUNER SIGNAL;

Everyday words: headlight, HID ballast, high beams.

# [LT-9] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5744E, text continued: GND; (BODY CONTROL; COMBI; SW; MODULE); OUTPUT OUTPUT OUTPUT OUTPUT OUTPUT; INPUT; M90; M91; 36; 35; 34; 33; 32; 52; W/R; W/G; G/B; Y/G; Y/R; PU/W; L/W; 10; COMBINATION; SWITCH; M29; M30; M66; REFER TO THE FOLLOWING.; 13; 12; 21; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; UNITS.]

# [LT-10] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5745E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-H/LAMP-02; : DATA LINE; BATTERY; IGNITION SWITCH; ON OR START; HEADLAMP; HIGH; LOW; 10A; 15A; RELAY; 71; 78; IPDM E/R; (INTELLIGENT; POWER; REFER TO; PG-POWER.; H/LP; HI; LO; +B; +IG; DISTRIBUTION; GND; CPU; MODULE; CAN-H; (POWER); (SIGNAL); ENGINE ROOM); CAN-L; E8; E9; 74; 86; 72; 76; 28; 30; 27; 20; 48; 49; 38;

# [LT-10] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5745E, text continued: 60; R/Y; R/W; BR; R/L; BRI; NEXT PAGE; E108; 2G; M15; 7G; TO LT-; H/LAMP-04; 39; 40; BCM; (BODY CONTROL MODULE); M90; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23; 22; 21; 19; 18; 17; E7; 37; 36; 35; 34; 33; 52; 51; 50; 47; 46; 45; 32; 31; 29; 26; 25; 24;
[Wiring diagram TKWT5745E, text continued: GY; 44; 43; 4241; 59; 58; 57; 56; 55; 54; 53; H.S.; -ELECTRICAL UNITS.]

# [LT-11] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT5746E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-H/LAMP-03; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; R/L; BR; PRECEDING; PAGE; R/W; R/Y; HIGH BEAM; SOLENOID; CONT; HID; FRONT; COMBINATION; LAMP LH; LAMP RH; HEADLAMP; E40; E24; HIGH AND; LOW; B/W; E12; F3; F103; F151; B113; 43; F152; B102; GY.]

# [LT-12] HEADLAMP (FOR USA) › Wiring Diagram — H/LAMP — (continued) — 2007 350Z service manual, Lighting System

[Wiring diagram TKWT2258E. Text read from the wiring diagram (labels only, connections are in the drawing): LT-H/LAMP-04; :DATA LINE; IGNITION SWITCH; BATTERY; ON OR START; FUSE; REFER TO; 10A; BLOCK; PG-POWER.; 14; 19; (J/B); M4; 5A; 8A; G/Y; R/W; DATA LINK; CONNECTOR; M8; TO LT-; H/LAMP-02; TO LAN-CAN; 23; 24; HIGH; BEAM; COMBINATION; METER; MM19; UNIFIED METER CONTROL UNIT; 22; 21; 10; 11; 12; L/OR; R/G; CAN-H; CAN-L; TX; RX; UNIFIED; (COMB;
[Wiring diagram TKWT2258E, text continued: METER); AND; A/C AMP.; M48; M30; M66; REFER TO THE FOLLOWING.; 161514131211109; 121110; M19; -FUSE BLOCK-JUNCTION; 76; 24232221; 20; 18; 17; 16; 1514; 13; BOX (J/B); 15; H.S.; GY.]
