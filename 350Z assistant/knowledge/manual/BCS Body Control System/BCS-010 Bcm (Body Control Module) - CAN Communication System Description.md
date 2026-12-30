# [BCS-10 to BCS-18] BCM (BODY CONTROL MODULE) — CAN Communication System Description — 2007 350Z service manual, Body Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BCS (Body Control System), BCS-10 to BCS-18 (BCS.pdf pages 10–18), parts group 284B2, Revision: 2006 November. Part 2 of 2 of the topic “BCM (BODY CONTROL MODULE)”.

In this file: CAN Communication System Description (BCS-10); CAN Communication Unit (BCS-10); Schematic (BCS-11); CONSULT-III Function (BCM) (BCS-15); CAN Communication Inspection Using CONSULT-III (Self-Diagnosis) (BCS-16); Removal and Installation of BCM (BCS-17).

# [BCS-10] BCM (BODY CONTROL MODULE) › CAN Communication System Description — 2007 350Z service manual, Body Control System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Modern vehicles are equipped with many electronic control units and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [BCS-10] BCM (BODY CONTROL MODULE) › CAN Communication Unit — 2007 350Z service manual, Body Control System

Refer to LAN-48, "CAN System Specification Chart" .

# [BCS-11] BCM (BODY CONTROL MODULE) › Schematic › COUPE MODELS — 2007 350Z service manual, Body Control System

[Wiring diagram TKWT5775E. Text read from the wiring diagram (labels only, connections are in the drawing): FUSE; BATTERY; ANext page; LINK; FUSIBLE; 55; 42; SECURITY INDICATOR LAMP; 23; KEY SWITCH; 37; IGNITION SWITCH; ON or START; 38; 11; ACC or ON; 41; MAP LAMP; DOOR; To NO; 48; REAR WIPER; OFF; MOTOR; o NO; 70; MOVE; VANITY MIRROR LAMP LH; 59; BCM (BODY CONTROL MODULE); ONo; STOP; DRIVER SIDE; DOOR SWITCH; 62; VANITY MIRROR LAMP RH; PASSENGER SIDE; 12; BACK DOOR SWITCH; 58; LUGGAGE ROOM LAMP; 64; PH: With telephone; IGNITION KEYHOLE; ILLUMINATION;
[Wiring diagram TKWT5775E, text continued: PH; TELEPHONE; DATA LINE; MICROPHONE :PH; To CAN system; IPDM E/R; (INTELLIGENT POWER; 39; DISTRIBUTION MODULE; (CPU); ENGINE ROOM); 40; 1 11; COMBINATION; UNIFIED; METER AND; 27; METER; 19; A/C AMP.; 57; 28; DATA LINK; CONNECTOR; 52.]

# [BCS-12] BCM (BODY CONTROL MODULE) › Schematic › COUPE MODELS (continued) — 2007 350Z service manual, Body Control System

[Wiring diagram TKWT4014E. Text read from the wiring diagram (labels only, connections are in the drawing): Preceding; page; WP: With power seat; 50; SIDE; DRIVER; PASSENGER; DOOR LOCK; ÃCTUATOR; AČTUATOR; BACK DOOR; OPENER ACTUATOR; 68; [M; DRIVER SIDE; DOOR LOCK ACTUATOR; (UNLOCK SENSOR); OPENER SWITCH; LOCKED; UNLOCKED; 30; DOOR KEY; POWER WINDOW; CYLINDER SWITCH; MAIN SWITCH; FULL; BETWEEN FULL N BETWEEN FULL FULL; LOCK; UNLOCK; 54; STROKE; STROKE AND N; WP; 53; 10; 22; 12; 16; SUB-SWITCH; BCM (BODY CONTROL MODULE); PASSENGER SIDE; SEAT; : WP; 36; 35;
[Wiring diagram TKWT4014E, text continued: 2345; 34; 33; 32; COMBINATION; SWITCH; 234; 21; NATS ANTENNA AMP.; 25; 19; 20; ENTRY RECEIVER; REMOTE KEYLESS; 18; TIRE PRESSURE WARNING; 15; CHECK CONNECTOR; 29; HAZARD; 45; FRONT; REAR; LAMP LH; (TURN SIGNAL); 46; LAMP RH.]

# [BCS-15] BCM (BODY CONTROL MODULE) › CONSULT-III Function (BCM) — 2007 350Z service manual, Body Control System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnostic test item | Check item, diagnostic test mode | Content |
|---|---|---|
| Inspection by part | WORK SUPPORT | Changes setting of each function. |
| Inspection by part | SELF-DIAG RESULTS | BCM performs self-diagnosis of CAN communication. |
| Inspection by part | DATA MONITOR | Displays the input data of BCM in real time. |
| Inspection by part | ACTIVE TEST | Gives a drive signal to a load to check the operation. |
| Inspection by part | CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |
| Inspection by part | ECU PART NUMBER | BCM part number can be read. |

# [BCS-15] BCM (BODY CONTROL MODULE) › CONSULT-III Function (BCM) › ITEMS OF EACH PART — 2007 350Z service manual, Body Control System

**NOTE:**
CONSULT-III displays systems equipped in the vehicle.
×: Applicable

| System and item | CONSULT-III display | Diagnostic test mode (Inspection by part) |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| System and item | CONSULT-III display | WORK SUPPORT | SELF− DIAG RESULTS | DATA MONI- TOR | CAN DIAG SUP- PORT MNTR | ACTIVE TEST | ECU PART NUM- BER | CON- FIGU- RATION |
| BCM | BCM | × | × |  | × |  | × | × NOTE |
| Power door lock system | DOOR LOCK | × |  | × |  | × |  |  |
| Rear window defogger | REAR DEFOGGER |  |  | × |  | × |  |  |
| Warning chime | BUZZER |  |  | × |  | × |  |  |
| Room lamp timer | INT LAMP | × |  | × |  | × |  |  |
| Remotecontrol entry system | MULTI REMOTE ENT | × |  | × |  | × |  |  |
| Headlamp | HEAD LAMP | × |  | × |  | × |  |  |

# [BCS-15] BCM (BODY CONTROL MODULE) › CONSULT-III Function (BCM) › ITEMS OF EACH PART (continued) — 2007 350Z service manual, Body Control System

(table continued)

| System and item | CONSULT-III display | Diagnostic test mode (Inspection by part) |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| System and item | CONSULT-III display | WORK SUPPORT | SELF− DIAG RESULTS | DATA MONI- TOR | CAN DIAG SUP- PORT MNTR | ACTIVE TEST | ECU PART NUM- BER | CON- FIGU- RATION |
| Wiper | WIPER | × |  | × |  | × |  |  |
| Turn signal lamp Hazard lamp | FLASHER |  |  | × |  | × |  |  |
| Blower fan switch signal A/C switch signal | AIR CONDITONER |  |  | × |  |  |  |  |
| Combination switch | COMB SW |  |  | × |  |  |  |  |
| NVIS | IMMU |  |  | × |  | × |  |  |
| Interior lamp battery saver | BATTERY SAVER | × |  | × |  | × |  |  |
| Trunk lid | TRUNK |  |  | × |  | × |  |  |

# [BCS-15] BCM (BODY CONTROL MODULE) › CONSULT-III Function (BCM) › ITEMS OF EACH PART (continued) — 2007 350Z service manual, Body Control System

(table continued)

| System and item | CONSULT-III display | Diagnostic test mode (Inspection by part) |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| System and item | CONSULT-III display | WORK SUPPORT | SELF− DIAG RESULTS | DATA MONI- TOR | CAN DIAG SUP- PORT MNTR | ACTIVE TEST | ECU PART NUM- BER | CON- FIGU- RATION |
| Vehicle security system | THEFT ALM | × |  | × |  | × |  |  |
| Retained power control | RETAINED PWR | × |  | × |  | × |  |  |
| Oil pressure switch | SIGNAL BUFFER |  |  | × NOTE |  | × |  |  |
| Low tire pressure warning system | AIR PRESSURE MONITOR | × | × | × |  | × |  |  |
| Panic alarm system | PANIC ALARM |  |  |  |  | × |  |  |

**NOTE:**
This item is displayed, but should not be used.

# [BCS-16] BCM (BODY CONTROL MODULE) › CONSULT-III Function (BCM) › WORK SUPPORT › Display Item List — 2007 350Z service manual, Body Control System

| Item | Description |
|---|---|
| RESET SETTING VALUE | Return a value set with WORK SUPPORT of each system to a default value in factory shipment. |

# [BCS-16] BCM (BODY CONTROL MODULE) › CAN Communication Inspection Using CONSULT-III (Self-Diagnosis) › 1. SELF-DIAGNOSIS RESULT CHECK — 2007 350Z service manual, Body Control System

| CONSULT-III display code | Diagnosis item |
|---|---|
| U1000 | INITIAL DIAG |
| U1000 | TRANSMIT DIAG |
| U1000 | ECM |
| U1000 | IPDM E/R |
| U1000 | METER / M&A |

Contents displayed
  No malfunction>>INSPECTION END Malfunction in CAN communication system>>After printing the monitor items, go to “CAN System”. Refer to
          LAN-48, "CAN System Specification Chart" .

# [BCS-17] BCM (BODY CONTROL MODULE) › Removal and Installation of BCM › REMOVAL — 2007 350Z service manual, Body Control System

1. Remove the dash side finisher (LH). Refer to EI-35, "BODY SIDE TRIM" .
[Figure SKIA1918E. Text in the figure: Screw.]
2. Disconnect BCM connector.
3. Remove bracket mounting screws to remove BCM and fuse block with bracket.
4. Raise the pawl of fuse block and remove bracket from fuse block to remove BCM.
[Figure SKIA1919E. Text in the figure: Pawl; Fuse block; BCM.]

# [BCS-17] BCM (BODY CONTROL MODULE) › Removal and Installation of BCM › INSTALLATION — 2007 350Z service manual, Body Control System

Installation is the reverse order of removal.
**NOTE:**
When replacing BCM perform initialization of NATS system and registration of all NATS ignition key IDs.
