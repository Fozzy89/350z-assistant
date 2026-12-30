# [PG-17 to PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) — CAN Communication System Description — 2007 350Z service manual, Power Supply, Ground and Circuit Elements — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section PG (Power Supply, Ground and Circuit Elements), PG-17 to PG-21 (PG.pdf pages 17–21), Revision: 2006 November. Part 1 of 2 of the topic “IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM)”.

In this file: CAN Communication System Description (PG-17); CAN Communication Unit (PG-17); Function of Detecting Ignition Relay Malfunction (PG-17); CONSULT-III Function (IPDM E/R) (PG-18); Auto Active Test (PG-20).

# [PG-17] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › IPDM E/R STATUS CONTROL — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

In order to save power, IPDM E/R switches status by itself based on each operating condition.
1. CAN communication status
    • CAN communication is normally performed with other control units.
    • Individual unit control by IPDM E/R is normally performed.
    • When sleep request signal is received from BCM, mode is switched to sleep waiting status.
2. Sleep waiting status
    • Process to stop CAN communication is activated.
    • All systems controlled by IPDM E/R are stopped. When 3 seconds have elapsed after CAN communication with other control units is stopped, mode switches to sleep status.
3. Sleep status
    • IPDM E/R operates in low power mode.
    • CAN communication is stopped.
    • When a change in CAN communication line is detected, mode switches to CAN communication status.
    • When a change in hood switch or ignition switch signal is detected, mode switches to CAN communication status.

# [PG-17] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CAN Communication System Description — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Modern vehicles are equipped with many electronic control units and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [PG-17] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CAN Communication Unit — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

Refer to LAN-48, "CAN System Specification Chart" .

# [PG-17] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Function of Detecting Ignition Relay Malfunction — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

• When contact point of integrated ignition relay is stuck and cannot be turned OFF, IPDM E/R turns ON parking lamp, license plate lamp and tail lamp for 10 minutes to indicate ignition relay malfunction.
• When a state of ignition relay having built-in does not agree with a state of Ignition switch signal input by a CAN communication from BCM, IPDM E/R lets tail lamp relay operate.

| Ignition switch signal | Ignition relay status | Tail lamp relay and daytime light relay*¹ |
|---|---|---|
| ON | ON | — |
| OFF | OFF | — |
| ON | OFF | — |
| OFF | ON | ON (10 minutes) |

    **NOTE:**
      • When the ignition switch is turned ON, tail lamp relay and daytime light relay are OFF.
      • *1: Canada model only

# [PG-18] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| Inspection Item, Diagnosis Mode | Description |
|---|---|
| SELF-DIAG RESULTS | The IPDM E/R performs diagnosis of the CAN communication and self-diagnosis. |
| DATA MONITOR | The input/output data of the IPDM E/R is displayed in real time. |
| CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |
| ACTIVE TEST | The IPDM E/R sends a drive signal to electronic components to check their operation. |

# [PG-18] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › SELF-DIAG RESULTS › Display Item List — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

| Display Items | CONSULT-III display code | Malfunction detecting condition | TIME |  | Possible causes |
|---|---|---|---|---|---|
| Display Items | CONSULT-III display code | Malfunction detecting condition | CRNT | PAST | Possible causes |
| NO DTC IS DETECTED.FURTHER TESTING MAY BE REQUIRED. | - | - | - | - | - |
| CAN COMM CIRC | U1000 | • If CAN communication reception/transmission data has a malfunction, or if any of the control units malfunction, data reception/ transmission cannot be confirmed. • When the data in CAN communication is not received before the specified time | × | × | Any of or several items below have errors. • TRANSMIT DIAG • ECM • BCM |

**NOTE:**
  The details for display of the period are as follows:
  • CRNT: Error currently detected with IPDM E/R.
  • PAST: Error detected in the past and memorized with IPDM E/R.

# [PG-18] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Items, Main Items, Selection From Menu — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

| Item name | CONSULT-III screen display | Display or unit | SELECT MONITOR ITEM |  |  | Description |
|---|---|---|---|---|---|---|
| Item name | CONSULT-III screen display | Display or unit | ALL SIG- NALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Description |
| Motor fan request | MOTOR FAN REQ | 1/2/3/4 | × | × | × | Signal status input from ECM |
| Compressor request | AC COMP REQ | ON/OFF | × | × | × | Signal status input from ECM |
| Parking request | TAIL&CLR REQ | ON/OFF | × | × | × | Signal status input from BCM |
| H/L LO request | HL LO REQ | ON/OFF | × | × | × | Signal status input from BCM |
| H/L HI request | HL HI REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Front fog request | FR FOG REQ*¹ | ON/OFF | × | × | × | — |

# [PG-18] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Items, Main Items, Selection From Menu (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Item name | CONSULT-III screen display | Display or unit | SELECT MONITOR ITEM |  |  | Description |
|---|---|---|---|---|---|---|
| Head lamp washer request | HL WASHER REQ*¹ | ON/OFF | × |  | × | — |
| Front wiper request | FR WIP REQ | STOP/1LOW/ LOW/HI | × | × | × | Signal status input from BCM |
| Wiper auto stop | WIP AUTO STOP | ACT P/STOP P | × | × | × | Output status of IPDM E/R |
| Wiper protection | WIP PROT | OFF/Block | × | × | × | Control status of IPDM E/R |
| Starter request | ST RLY REQ*² | ON/OFF | × |  | × | Status of input signal |
| Ignition relay status | IGN RLY | ON/OFF | × | × | × | Ignition relay status monitored with IPDM E/R |

Rear window defogger
          RR DEF REQ    ON/OFF    ×    ×    ×    Signal status input from BCM
request

# [PG-19] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Items, Main Items, Selection From Menu (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

| Item name | CONSULT-III screen display | Display or unit | SELECT MONITOR ITEM |  |  | Description |
|---|---|---|---|---|---|---|
| Item name | CONSULT-III screen display | Display or unit | ALL SIG- NALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Description |
| Oil pressure switch | OIL P SW *¹ | OPEN/CLOSE | × |  | × | — |
| Day time light request | DTRL REQ *³ | ON/OFF | × |  | × | Signal status input from BCM |
| Hood switch | HOOD SW*¹ | ON/OFF | × |  | × | — |
| Theft warning horn request | THFT HRN REQ | ON/OFF | × |  | × | Signal status input from BCM |
| Horn chirp | HORN CHIRP | ON/OFF | × |  | × | Output status of IPDM E/R |

**NOTE:**
  • Perform monitoring of IPDM E/R data with the ignition switch ON. When the ignition switch is at ACC, the display may not be correct.
  • *1: This items is displayed, but does not function.

# [PG-19] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Items, Main Items, Selection From Menu (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

• *2: The vehicle without intelligent key system displays only ON without change.
  • *3: Only the vehicle with daytime light system operates.
**ACTIVE TEST**
**Display Item List**

| Test item | CONSULT-III screen display | Description |
|---|---|---|
| Tail lamp operation | TAIL LAMP | With a certain ON-OFF operation, the tail lamp relay can be operated. |
| Rear window defogger operation | REAR DEFOGGER | With a certain ON-OFF operation, the rear window defogger relay can be operated. |
| Front wiper (HI, LO) operation | FRONT WIPER | With a certain operation (OFF, HI ON, LO ON), the front wiper relay (Lo, Hi) can be operated. |
| Cooling fan operation | MOTOR FAN | With a certain operation (1,2,3,4), the cooling fan can be operated. |
| Headlamp washer NOTE ¹ | HEAD LAMP WASHER | — |

# [PG-19] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › CONSULT-III Function (IPDM E/R) › ACTIVE TEST › Display Item List (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Test item | CONSULT-III screen display | Description |
|---|---|---|
| Lamp (HI, LO, FOG NOTE ² ) operation | LAMPS | With a certain operation (OFF, HI ON, LO ON, FOG ON NOTE ), the lamp relay (Lo, Hi, Fog NOTE ) can be operated. |
| Horn operation | HORN | Push “ON” button, horn relay operates 20 ms. |

**NOTE:**
  1. Headlamp washer item is displayed, but it cannot be tested.
  2. Fog lamp item is displayed, but it cannot be tested.

# [PG-20] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › DESCRIPTION — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

In auto active test mode, operation inspection can be performed when IPDM E/R sends a drive signal to the following systems:
• Rear window defogger
• Front wipers
• Parking lamp, license plate lamp and tail lamp
• Headlamps (Hi, Lo)
• A/C compressor (magnetic clutch)
• Cooling fan
**OPERATION PROCEDURE**
1. Close hood and front door (passenger side), and then lift wiper arms away from windshield (to prevent glass damage by wiper operation).
    **NOTE:**
    When auto active test is performed with hood opened, sprinkle water on windshield beforehand.
2. Turn ignition switch OFF.
3. Turn ignition switch ON, and, within 20 seconds, press driver's front door switch 10 times (close other door). Then turn ignition switch OFF.
4. Turn ignition switch ON within 10 seconds after ignition switch OFF.
5. When auto active test mode is actuated, horn chirps once. Oil pressure warning lamp starts blinking.
6. After a series of operations is repeated three times, auto active test is completed.
    **NOTE:**

Everyday words: test fans, headlights and wipers without a scan tool.

# [PG-20] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › OPERATION PROCEDURE (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

When auto active test mode has to be cancelled halfway, turn ignition switch OFF.
    **CAUTION:**
    **Be sure to inspect BL-38, "Check Door Switch"  when the auto active test cannot be performed.**
**INSPECTION IN AUTO ACTIVE TEST MODE**
When auto active test mode is actuated, the following eight steps are repeated three times.
[Figure PKIB6170E. Text in the figure: 7. Cooling fan (Lo 5 sec. →Hi 5 sec.); 1. Rear window defogger (10 sec.); 2. Front wiper (Lo 5 sec.→ Hi 5 sec.); 6. A/C compressor; 3. Parking lamps ·Licence plate lamps·Tail lamps (10 sec.); (ON-OFF five times); 5. Headlamp (Hi ON-OFF five times); 4. Headlamp (Lo 10 sec.).]
**NOTE:**
It takes 10 seconds from 3 to 4.

Everyday words: test fans, headlights and wipers without a scan tool.

# [PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › INSPECTION IN AUTO ACTIVE TEST MODE › Concept of Auto Active Test — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

• IPDM E/R actuates auto active test mode when it receives door switch signal from BCM via CAN communication line. Therefore, when auto active test mode is activated successfully, CAN communication between IPDM E/R and BCM is normal.
• If any of systems controlled by IPDM E/R cannot be operated, possible cause can be easily diagnosed using auto active test.
Diagnosis chart in auto active test mode

| Symptom | Inspection contents |  | Possible cause |
|---|---|---|---|
| Rear window defogger does not operate. | Perform auto active test. Does rear window defogger operate? | YES | • BCM signal input circuit |
| Rear window defogger does not operate. | Perform auto active test. Does rear window defogger operate? | NO | • Rear window defogger relay circuit • Open circuit of rear window defogger • IPDM E/R malfunction |

Everyday words: test fans, headlights and wipers without a scan tool.

# [PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › INSPECTION IN AUTO ACTIVE TEST MODE › Concept of Auto Active Test (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Symptom | Inspection contents |  | Possible cause |
|---|---|---|---|
| Any of front wipers, tail and parking lamps, front fog lamps, and head lamps (Hi, Lo) do not operate. | Perform auto active test. Does system in question operate? | YES | • BCM signal input system |

# [PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › INSPECTION IN AUTO ACTIVE TEST MODE › Concept of Auto Active Test (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Symptom | Inspection contents |  | Possible cause |
|---|---|---|---|
| Any of front wipers, tail and parking lamps, front fog lamps, and head lamps (Hi, Lo) do not operate. | Perform auto active test. Does system in question operate? | NO | • Lamp/wiper motor malfunction • Lamp/wiper motor ground circuit malfunction • Harness/connector malfunction between IPDM E/R and system in question • IPDM E/R (integrated relay) malfunction |

# [PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › INSPECTION IN AUTO ACTIVE TEST MODE › Concept of Auto Active Test (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Symptom | Inspection contents |  | Possible cause |
|---|---|---|---|
| A/C compressor does not operate. | Perform auto active test. Does magnetic clutch operate? | YES | • BCM signal input circuit • CAN communication signal between BCM and ECM. • CAN communication signal between ECM and IPDM E/R |
| A/C compressor does not operate. | Perform auto active test. Does magnetic clutch operate? | NO | • Magnetic clutch malfunction • Harness/connector malfunction between IPDM E/R and magnetic clutch • IPDM E/R (integrated relay) malfunction |

# [PG-21] IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM) › Auto Active Test › INSPECTION IN AUTO ACTIVE TEST MODE › Concept of Auto Active Test (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

(table continued)

| Symptom | Inspection contents |  | Possible cause |
|---|---|---|---|
| Cooling fan does not operate. | Perform auto active test. Does cooling fan operate? | YES | • ECM signal input circuit • CAN communication signal between ECM and IPDM E/R |
| Cooling fan does not operate. | Perform auto active test. Does cooling fan operate? | NO | • Cooling fan motor malfunction • Harness/connector malfunction between IPDM E/R and cooling fan motor • IPDM E/R (integrated relay) malfunction |
