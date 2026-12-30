# [DI-67 to DI-70] A/T INDICATOR — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-67 to DI-70 (DI.pdf pages 67–70), parts group 24814, Revision: 2006 November.

In this file: System Description (DI-67); Wiring Diagram — AT/IND — (DI-68); CONSULT-III Function (METER A/C AMP) (DI-70); A/T Indicator Is Malfunction (DI-70).

# [DI-67] A/T INDICATOR › System Description — 2007 350Z service manual, Driver Information System

A/T position is displayed in the A/T indicator in the combination meter.
**MANUAL MODE**
• Unified meter and A/C amp. reads manual mode signal and shift-up/down signal from A/T device, and transmits the signals to TCM with CAN communication.
• TCM processes manual mode signal and shift-up/down signal, and transmits manual mode indicator signal and A/T position indicator signal to unified meter and A/C amp. with CAN communication.
• Unified meter and A/C amp. transmits manual mode indicator signal and A/T position indicator signal to combination meter with the communication line.
• Combination meter displays A/T gear position and manual mode indicator according to A/T position indicator signal and manual mode indication signal.

# [DI-67] A/T INDICATOR › System Description › NOT MANUAL MODE — 2007 350Z service manual, Driver Information System

• Unified meter and A/C amp. reads not manual mode signal from A/T device, and transmits the signals to TCM with CAN communication.
• TCM transmits A/T position indicator signal to unified meter and A/C amp. with CAN communication.
• Unified meter and A/C amp. transmits A/T position indicator signal to combination meter with the communication line.
• Combination meter displays A/T shift position according to A/T position indicator signal.
[Figure PKIC4660E. Text in the figure: • Manual mode signal; A/T device; • Not manual mode signal; • Manual mode shift up signal; • Manual mode shift down signal; Combination meter; Unified meter; P range signal; and; A/T indicator; A/C amp.; • A/T position indicator; CAN L; signal; CAN H; • Manual mode indicator; TCM; • Manual mode indicator signal; • A/T position indicator signal.]

# [DI-68] A/T INDICATOR › Wiring Diagram — AT/IND — — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5732E. Text read from the wiring diagram (labels only, connections are in the drawing): DI-AT/IND-01; BATTERY; IGNITION SWITCH; ON OR START; D:DATA LINE; 10A; FUSE BLOCK; REFER TO PG-POWER.; 19; 12; (J/B); M4; 8A; 2A; R/W; Y/G; >NEXT PAGE; 21; 22; BATT; IGN; UNIFIED; METER AND; SHIFT; MANUAL SHIFT; MODE; DOWN; AUTO; A/C AMP.; CAN-H; CAN-L; UP SW; SW; MODE SW; M48; M49; 11; 14; 13; G/R; W/R; PU; G/OR; TO; R/L;

# [DI-68] A/T INDICATOR › Wiring Diagram — AT/IND — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5732E, text continued: TO LT-ILL; LAN-CAN; NEXT; 10; PAGE; A/T; UP; MANUAL; DEVICE; M47; M72; 25H; 24H; POSITION SELECT; SWITCH; SELECT; ILLUMINATION; F102; R/Y; BR; L/Y; TCM; (TRANSMISSION; ASSEMBLY; CONTROL; F6; MODULE); F502; M66; M30; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); 23; 24; 25; 26; 27; 28; 15; 16; 17; 18;
[Wiring diagram TKWT5732E, text continued: 20; GY; 29; 30; 31; 32; 33; 34; 35; 36; H.S.; 123; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [DI-69] A/T INDICATOR › Wiring Diagram — AT/IND — (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT2309E. Text read from the wiring diagram (labels only, connections are in the drawing): DI-AT/IND-02; :DATA LINE; IGNITION SWITCH; ON OR START; FUSE BLOCK; REFER TO; 10A; 14; (J/B); PG-POWER.; M4; 5A; G/Y; PRECEDING; R/W; PAGE; 24; 23; COMBINATION; UNIFIED METER CONTROL UNIT; METER; (WITH A/T INDICATOR); M19; 21; 22; 10; 11; 12; R/G; L/OR; RX (COMB; 19; TX (COMB; MÈTER); METER AND; UNIFIED; A/C AMP.; GND; M48; M49; (POWER); 29; 30; DATA LINK; CONNECTOR;
[Wiring diagram TKWT2309E, text continued: M8; M66; M30; REFER TO THE FOLLOWING.; 161514131211 109; 1211; -FUSE BLOCK-JUNCTION; 20; 18; 17; 16; 15; 13; BOX (J/B); 25; 26; 27; 28; GY; 31; 32; 33; 34; 35; 36; H.S..]

# [DI-70] A/T INDICATOR › CONSULT-III Function (METER A/C AMP) — 2007 350Z service manual, Driver Information System

Refer to DI-47, "CONSULT-III Function (METER A/C AMP)"  in “UNIFIED METER AND A/C AMP”.

# [DI-70] A/T INDICATOR › A/T Indicator Is Malfunction › 1. CHECK A/T INDICATOR SEGMENTS — 2007 350Z service manual, Driver Information System

Perform self-diagnosis mode of combination meter. Refer to DI-15, "OPERATION PROCEDURE" . Are all segments displayed?
[Figure PKIA1856E. Text in the figure: MLO.]
  YES    >> GO TO 2.
  NO    >> Replace combination meter.

# [DI-70] A/T INDICATOR › A/T Indicator Is Malfunction › 2. CHECK UNIFIED METER AND A/C AMP. (CONSULT-III) — 2007 350Z service manual, Driver Information System

Perform self-diagnosis of unified meter and A/C amp. Refer to DI-47, "CONSULT-III Function (METER A/C AMP)" . Self-diagnostic results
  No malfunction detected>>GO TO 3. Malfunction detected>> Check applicable parts, and repair or replace corresponding parts.

# [DI-70] A/T INDICATOR › A/T Indicator Is Malfunction › 3. CHECK UNIFIED METER AND A/C AMP. INPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Use “DATA MONITOR” of “METER A/C AMP” on CONSULT-III. Confirm each indication on the monitor when shifting the selector lever.

| CONSULT-II display | Selector lever position | Status |
|---|---|---|
| AT-M IND | Manual mode range | ON |
| AT-M IND | Except for manual mode range | OFF |
| AT-M GEAR | Manual mode range (shift up or down) | 5–1 |
| AT-M GEAR | Except for manual mode range | 1 |
| P RANGE IND | P range | ON |
| P RANGE IND | Except for P range | OFF |
| R RANGE IND | R range | ON |
| R RANGE IND | Except for R range | OFF |
| N RANGE IND | N range position | ON |
| N RANGE IND | Except for N range | OFF |
| D RANGE IND | D range position | ON |
| D RANGE IND | Except for D range | OFF |

OK or NG
  OK    >> Replace combination meter.
  NG    >> GO TO 4.

# [DI-70] A/T INDICATOR › A/T Indicator Is Malfunction › 4. CHECK TCM (CONSULT-III) — 2007 350Z service manual, Driver Information System

Perform TCM self-diagnosis. Refer to AT-84, "CONSULT-III Function (TRANSMISSION)" . Self-diagnostic results
  No malfunction detected>>Replace unified meter and A/C amp. Malfunction detected>>Check applicable parts, and repair or replace corresponding parts.
