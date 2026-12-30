# [GW-56 to GW-63] REAR WINDOW DEFOGGER — Component Parts and Harness Connector Location — 2007 350Z service manual, Glass, Window System and Mirrors — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section GW (Glass, Window System and Mirrors), GW-56 to GW-63 (GW.pdf pages 56–63), parts group 25350, Revision: 2006 November. Part 1 of 4 of the topic “REAR WINDOW DEFOGGER”.

In this file: Component Parts and Harness Connector Location (GW-56); System Description (GW-56); CAN Communication System Description (GW-58); CAN Communication Unit (GW-58); Schematic– DEF – / For Coupe (GW-59); Wiring Diagram –DEF– / For Coupe (GW-60); Schematic – DEF – / For Roadster (GW-63).

# [GW-56] REAR WINDOW DEFOGGER › Component Parts and Harness Connector Location — 2007 350Z service manual, Glass, Window System and Mirrors

[Figure PIIB3830E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Battery; 40A; 10A; -10A; 20A; 15A; Fuse and fusible; Fuse block (J/B) fuse layout; IPDM E/R fuse layout; link box; View with dash side LH removed; View with cowl top removed; View with console finisher removed; Fuse block (J/B); IPDM E/R; Oll; E4; E8; E9; A/C controller; M4; M5; connector; M206; E101; E102; BCM (Body; Control Module); 060; M991; Fuse and; Unified meter and A/C amp.; fusible link box; M49; M50; With auto A/C J∪ LL; Rear window defogger; Rear window defogger switch; B202; B203; : Roadster; (built in A/C controller); D104; D211; : Coupe.]

Everyday words: rear defroster not working.

# [GW-56] REAR WINDOW DEFOGGER › System Description — 2007 350Z service manual, Glass, Window System and Mirrors

The rear window defogger system is controlled by BCM (Body Control Module) and IPDM E/R (Intelligent Power Distribution Module Engine Room). The rear window defogger operates only for approximately 15 minutes. Power is supplied at all times
• through 20A fuse [No. 75 and 80, located in the IPDM E/R]
• to rear window defogger relay terminal 3 and 6.
• through 40A fusible link (letter F , located in the fuse and fusible link box)
• to BCM terminal 55.
• through 10A fuse [No. 18, located in the fuse block (J/B)]
• to BCM terminal 42.
• through 10A fuse [No. 19, located in the fuse block (J/B)]
• to unified meter and A/C amp. terminal 21.
With the ignition switch turned to ON or START position, power is supplied
• through 10A fuse [No. 1, located in the fuse block (J/B)]
• to BCM terminal 38.
• through 10A fuse [No. 12, located in the fuse block (J/B)]

Everyday words: rear defroster not working.

# [GW-56] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

• to unified meter and A/C amp. terminal 22 and rear window defogger relay terminal 1
• and then through unified meter and A/C amp.
• to A/C controller (rear window defogger switch) terminal 72 and 84.

# [GW-57] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

Ground is supplied
• to BCM terminal 52
• through body grounds M30, and M66.
• to unified meter and A/C amp. terminal 29 and 30
• through body grounds M30 and M66.
• to internal CPU of IPDM E/R terminal 38 and 60
• through body grounds E17, E43, B102 (with VDC system or navigation system) and F152 (without VDC system and navigation system).
When A/C controller (rear window defogger switch) is turned ON, Rear window defogger switch signals are transmitted,
• through A/C controller terminal 87
• to unified meter and A/C amp.
Then ground is supplied
• to BCM terminal 9
• through unified meter and A/C amp. terminal 38
• through unified meter and A/C amp. terminal 30
• through body grounds M30 and M66.

# [GW-57] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

Then BCM recognizes that rear window defogger switch is turned ON. Then it sends rear window defogger switch signals to IPDM E/R via DATA LINE (CAN H, CAN L). When IPDM E/R receives rear window defogger switch signals, Ground is supplied
• to rear window defogger relay terminal 2
• through IPDM E/R terminal 52
• through internal CPU of IPDM E/R
• through IPDM E/R terminal 60
• through body grounds E17, E43, B102 (with VDC system or navigation system),  F152 (without VDC system and navigation system), and then rear window defogger relay is energized.
When rear window defogger relay is turned ON, Signals are transmitted
• to rear window defogger terminal 1
• through rear window defogger relay terminals 5 and 7 (For Coupe)
• through rear window defogger relay terminal 5. (For Roadster)

# [GW-57] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

Rear window defogger terminal 2 is grounded through body ground D212. (For Coupe) Rear window defogger terminal 2 is grounded through body ground B5, B6 and T14. (For Roadster) With power and ground supplied, rear window defogger filaments heat and defog the rear window. When rear window defogger relay is turned ON, Power is supplied
• through rear window defogger relay terminals 5 and 7 (For Coupe)
• through rear window defogger relay terminal 7 (For Roadster)
• through fuse block (J/B) terminal 2C
• through 10A fuse [No. 8, located in the fuse block (J/B)]
• through fuse block (J/B) terminal 5B
• to door mirror defogger (Driver side and passenger side) terminal 2.
Door mirror defogger (Driver side and passenger side) terminal 1 is grounded through body grounds M30 and M66. With power and ground supplied, door mirror defogger filaments heat and defog the mirror. When rear window defogger relay is turned ON, Power is supplied
• through rear window defogger relay terminals 5 and 7 (For Coupe)

# [GW-57] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

• through rear window defogger relay terminal 5. (For Roadster)
• to unified meter and A/C amp. terminal 56
Then ground is supplied

# [GW-58] REAR WINDOW DEFOGGER › System Description (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

• to A/C controller terminal 78
• through unified meter and A/C amp.
• through unified meter and A/C amp. terminal 29 and 30
• through body grounds M30 and M66.
This energizes rear window defogger indicator.

# [GW-58] REAR WINDOW DEFOGGER › CAN Communication System Description — 2007 350Z service manual, Glass, Window System and Mirrors

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

Everyday words: rear defroster not working.

# [GW-58] REAR WINDOW DEFOGGER › CAN Communication Unit — 2007 350Z service manual, Glass, Window System and Mirrors

Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: rear defroster not working.

# [GW-59] REAR WINDOW DEFOGGER › Schematic– DEF – / For Coupe — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT0972E. Text read from the wiring diagram (labels only, connections are in the drawing): To CAN; CONNECTOR; system; ISTRIBUTION; NGINE ROOM); LINK; GENT; DATA; E/R; DATA LINE; IPDM; FUSE; 40; 39; BCM (BODY CONTROL MODULE); FUSIBLE; 52; 38; IGNITION SWITCH; ACC or ON; IGNIION STITCH; 30; ON or START; UNIFIED METER AND A/C AMP.; CONTROLLER; 21; (PASSENGER SIDE); 87; DOOR MIRROR; OOR MIRROR; OGGER); 48; 78; EF; 56; DOR MIRROR; GGER; (DRIVER SIDE); DEFOGGER); OW; REAR; REAR WINDOW; DEFOGGER; BATTERY.]

Everyday words: rear defroster not working.

# [GW-60] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1595E. Text read from the wiring diagram (labels only, connections are in the drawing): IGNITION SWITCH; GW-DEF-01; BATTERY; ON OR START; 10A; 12; FUSE BLOCK; (J/B); REFER TO PG-POWER.; 19; M4; E102; 8A; 2A; 2D; R/W; Y/G; 18; G/R; E106; B2; TO GW-DEF-03; B/W; 71J; M12; B1; L/R; NEXT PAGE; 21; 22; 56; 38; BATT; IGN; RR/DEF; F/B; ON; UNIFIED METER; AND A/C AMP.; GND; PUSH; SW SEL; M49; M50; (POWER);

Everyday words: rear defroster not working.

# [GW-60] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1595E, text continued: VBL; LED; SW; #3; 29; 30; 72; 78; 84; 87; SEL; A/C; CONTROLLER; M206; M66; M30; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 23; 24; 25; 26; 27; 28; 37; 39; 40; 41; 42; 43; 44; 45; 46; 47; JUNCTION (SMJ); 31; 32; 33; 34; 35; 36; GY; 48; 49; 50;
[Wiring diagram TIWT1595E, text continued: 51; 52; 53; 54; 55; 57; 58; 59; 60; H.S.; -FUSE BLOCK-; JUNCTION BOX (J/B); 7172737475767778798081828384858687888990; 11; 13; 14; 15; 16; 17; 10; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [GW-61] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT2277E. Text read from the wiring diagram (labels only, connections are in the drawing): GW-DEF-02; BATTERY; IGNITION SWITCH; ON OR START; ACC OR ON; FUSE; 40A; 10A; BLOCK; 15A; IPDM E/R; REFER TO; 18; (J/B); 71; 78; (INTELLIGENT; PG-POWER.; M4; POWER; DISTRIBUTION; 1A; 12A; MODULE; +IG; +B; ENGINE; GY; LG; GND; CPU; ROOM); CAN-H; CAN-L (POWER) (SIGNAL); E8; E9; 48; 49; 38; 60; TO; ■G; IG; EC-MAIN; E108;

# [GW-61] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT2277E, text continued: W/L; 71G; M15; 2G; 7G; LAN-CAN; 55; 42; 11; 39; 40; 14; BAT; IGN; ACC; CAN-L; BCM; (F/L); (FUSE); (BODY CONTROL; DATA LINK; MODULE); CONNECTOR; RR DEF; SW; M90; M91; M8; 52; L/R; E12; PRECEDING; F3; PAGE; F103; : DATA LINE; F151; : WITH VDC SYSTEM,; B113; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; M30; M66; E43;
[Wiring diagram TIWT2277E, text continued: E17; F152; B102; REFER TO THE FOLLOWING.; 1615141312; 1110; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL; 37; 36; 35; 34; 33; 51; 50; 47; 46; 45; UNITS; 44; 43; 41; 59; 58; 57; 56; 54; 53; H.S..]

# [GW-62] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1597E. Text read from the wiring diagram (labels only, connections are in the drawing): GW-DEF-03; BATTERY; IPDM E/R; FUSE; BLOCK; 20A; (INTELLIGENT; 10A; (J/B); 75; 80; POWER; M5; E101; REFER TO PG-POWER.; MODULE; DISTRIBUTION; ENGINE ROOM); 2C; 5B; RR; CPU; E4; DEF RLY; 52; E107; E106; M11; M74; B3; 12; B2; 10K; D1; 7L; D31; B/W; W/R; P/B; REAR WINDOW; DOOR MIRROR; DEFOGGER; (DRIVER SIDE); (PASSENGER SIDE); (DOOR MIRROR;

# [GW-62] REAR WINDOW DEFOGGER › Wiring Diagram –DEF– / For Coupe (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1597E, text continued: RELAY; DEFOGGER); B34; D2; D32; G/R; DEF-01; TO GW-; B39; 31K; 31L; D102; D104; D212; M30; M66; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 51; 50; 49; 48; 47; 46; 45; E9; 10; JUNCTION (SMJ); 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 11; 13; 14; 15; 16; 17; 18; -FUSE BLOCK-;
[Wiring diagram TIWT1597E, text continued: JUNCTION BOX (J/B); BR; GY; D211.]

