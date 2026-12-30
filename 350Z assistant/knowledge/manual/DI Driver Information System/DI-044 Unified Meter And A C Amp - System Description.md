# [DI-44 to DI-48] UNIFIED METER AND A/C AMP — System Description — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-44 to DI-48 (DI.pdf pages 44–48), parts group 27760, Revision: 2006 November. Part 1 of 3 of the topic “UNIFIED METER AND A/C AMP”.

In this file: System Description (DI-44); Schematic (DI-46); CONSULT-III Function (METER A/C AMP) (DI-47).

# [DI-44] UNIFIED METER AND A/C AMP › System Description › DESCRIPTION — 2007 350Z service manual, Driver Information System

• For the unified meter and A/C amp., the signal required for controlling the combination meter and triple meter are integrated in the A/C auto amp.
[Figure SKIB0018E. Text in the figure: Unified meter and A/C amp..]
• Unified meter and A/C amp. corresponds a CONSULT-III function (self-diagnosis results, CAN diagnosis support monitor and data monitor).
**COMBINATION METER CONTROL FUNCTION**
• Unified meter and A/C amp. receives necessary information for combination meter from each unit.
• Unified meter and A/C amp. converses with the combination meter transmits a signal through with communication line (TX, RX) between unified meter and A/C amp. and combination meter.
**Input/output signals between unified meter and A/C amp. and combination meter.**

# [DI-44] UNIFIED METER AND A/C AMP › System Description › COMBINATION METER CONTROL FUNCTION (continued) — 2007 350Z service manual, Driver Information System

| Unit | Input | Output |
|---|---|---|
| Unified meter and A/C amp. | • Seat belt buckle switch signal (Driver's side) • Trip computer mode switch signal • Trip computer setting switch signal • Illumination control nighttime required signal • Refuel status signal • Vehicle speed signal • Low-fuel warning lamp condition signal • Self-diagnosis condition signal • Odo/trip switch signal • Delivery destination data signal • Combination meter receive error signal • Combination meter specifications signal • Triple meter specifications signal | • Engine speed signal • Engine coolant temperature signal • Fuel level sensor signal (resistance value) • Malfunction indicator lamp signal • ABS warning lamp signal • Tire pressure warning lamp signal • Brake warning lamp signal • Oil pressure warning lamp signal • Turn indicator signal • High beam request signal • VDC OFF indicator lamp signal • TCS OFF indicator lamp signal • SLIP indicator lamp signal • CRUISE indicator lamp signal • SET indicator lamp signal • A/T CHECK |

# [DI-44] UNIFIED METER AND A/C AMP › System Description › COMBINATION METER CONTROL FUNCTION (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Unit | Input | Output |
|---|---|---|
| Unified meter and A/C amp. |  | indicator lamp signal • A/T position indicator signal • Manual mode indicator signal • Manual mode gear position signal • Shift-up indicator setting signal • CAN communication condition signal of A/T • Door switch signal • Position lights request signal • Buzzer output signal |

**NOTE:**
Combination meter performs fail-safe operation when unified meter and A/C amp. communication is malfunctioning. Refer to DI-7, "FAIL-SAFE"  .

# [DI-45] UNIFIED METER AND A/C AMP › System Description › TRIPLE METER CONTROL FUNCTION — 2007 350Z service manual, Driver Information System

• Unified meter and A/C amp. receives necessary information for triple meter from each unit.
• Unified meter and A/C amp. calculates necessary information for trip computer.
• Unified meter and A/C amp. converses with the combination meter transmits a signal with through communication line (TX, RX) between unified meter and A/C amp. and triple meter.
**Input/output signals between unified meter and A/C amp. and triple meter**

| Unit | Input | Output |
|---|---|---|
| Unified meter and A/C amp. | • LCD indication condition signal • Shift-up indicator setting signal • Oil pressure warning lamp signal • Triple meter receive error signal | • Ambient air temperature signal • Ambient air temperature warning signal • Trip distance signal • Trip time signal • Average vehicle speed signal • Average fuel consumption signal • Vehicle speed signal • DTE (Distance to empty) signal • DTE (Distance to empty) warning signal • Tire pressure warning signal • Trip computer mode switch signal |

# [DI-45] UNIFIED METER AND A/C AMP › System Description › TRIPLE METER CONTROL FUNCTION (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Unit | Input | Output |
|---|---|---|
| Unified meter and A/C amp. | • LCD indication condition signal • Shift-up indicator setting signal • Oil pressure warning lamp signal • Triple meter receive error signal | • Trip computer setting switch signal • Self-diagnosis condition signal • Odo/trip switch signal • Triple meter specifications signal |

**NOTE:**
Triple meter performs fail-safe operation when unified meter and A/C amp. communication is malfunctioning. Refer to DI-29, "FAIL- SAFE" .

# [DI-45] UNIFIED METER AND A/C AMP › System Description › A/C AUTO AMP. FUNCTION — 2007 350Z service manual, Driver Information System

Unified meter and A/C amp. controls each operation for A/C auto amp. Regarding A/C control, refer to ATC-24, "AIR CONDITIONER CONTROL"   in ATC section.
**OTHER FUNCTIONS**
**Signal Buffer Function**
Unified meter and A/C amp. transmits each signal to other units with CAN communication.

# [DI-46] UNIFIED METER AND A/C AMP › Schematic — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5725E. Text read from the wiring diagram (labels only, connections are in the drawing): IGNITION SWITCH; BATTERY; ON or START; ACC or ON; FUSE; STOP; A/C; REAR; LAMP; RELAY; WINDOW; DEFOGGER; SWITCH; (*); BLOWER; COMPRESSOR; MOTOR; MAGNET; AMBIENT; 22; 46; CLUTCH; SENSOR; 39; 53; SUNLOAD; IPDM E/R; (INTELLIGENT; lo; IGNITION; POWER; 50; DISTRIBUTION; MODULE; IN-VEHICLE; 21; ENGINE ROOM); (CPU); 40; 56; INTAKE; AIR MIX; MODE; DOOR MOTOR; 41;

# [DI-46] UNIFIED METER AND A/C AMP › Schematic (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5725E, text continued: To rear window; defogger or; 49; mirror defogger; 71; 72; 43; DATA LINE; DATA LINK; 73; 54; CONNECTOR; 75; 76; A/T DEVICE; 78; 80; UP; POSITION; To CAN; 81; SELECT; system; CONTROLLER 82; 14; DOWN; 83; UNIFIED; MANUAL; ASSEMBLY :A; A/T; 84; METER; 13; AUTO; 85; AND A/C AMP.; 86; 87; TCM; 89; (TRANSMISSION; CONTROL; 06; 11;
[Wiring diagram TKWT5725E, text continued: MODULE); COMBINATION METER; 38; BCM; 42; 27; (BODY; 57; 28; 19; UNIT; 20; 26; FUEL LEVEL SENSOR UNIT; 114; 113; RS; AND FUEL PUMP (MAIN); ECM; 111; 105; 116; TRIPLE METER; 36; FUEL LEVEL; 10; UNIT (SUB); CPU; REFRIGERANT; PRESSURE; 34; PH; OIL; WN; 30; 29; 23; 66; SOFT TOP; PASSENGER SIDE; NAVI CONTROL; : With A/T; CONTROL UNIT; SEAT CONTROL UNIT; STEERING;

# [DI-46] UNIFIED METER AND A/C AMP › Schematic (continued) — 2007 350Z service manual, Driver Information System

[Wiring diagram TKWT5725E, text continued: UNIT : PH; TEL ADAPTER; : With telephone; : RS; : WN; : Roadster models; : With navigation system; * : This relay is built into the IPDM E/R; (Intelligent power distribution module engine room)..]

# [DI-47] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) — 2007 350Z service manual, Driver Information System

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| System | Diagnosis mode | Description |
|---|---|---|
| METER A/C AMP | SELF-DIAG RESULTS | Unified meter and A/C amp. check the conditions and displays memorized erro. |
| METER A/C AMP | DATA MONOTOR | Displays unified meter and A/C amp. input data in real time. |

# [DI-47] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › SELF-DIAGNOSTIC RESULTS › Display Item List — 2007 350Z service manual, Driver Information System

| Display item [Code] | Malfunction is detected when... | Reference page |
|---|---|---|
| CAN COMM CIRC [U1000] | When unifield meter and A/C amp. is not transmitting or receiving CAN communication signal for 2 seconds or less. | DI-50 |
| T/METER COMM CIRC [B2201] | Malfunction is detected in communication of between triple meter and unified meter and A/C amp. | DI-50 |
| METER COMM CIRC [B2202] | Malfunction is detected in communication of between combination meter and unified meter and A/C amp. | DI-52 |
| VEHICLE SPEED CIRC [B2205] | When an erroneous signal is input. CAUTION: Even when there is no malfunction on speed signal system, malfunction may be misinterpreted when battery has low voltage (when maintaining 7 - 8 V for about 2 seconds). | DI-55 |

**NOTE:**
“TIME” means the following.
• 0: Means detected malfunction at present.

# [DI-47] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › SELF-DIAGNOSTIC RESULTS › Display Item List (continued) — 2007 350Z service manual, Driver Information System

• 1-63: Means detected malfunction in past. (Displays number of ignition switch OFF → ON after detecting malfunction. “Self-diagnosis result” is erased when exceeding “63”.)
**DATA MONITOR**
**Display Item List**

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| SPEED METER [km/h] or [mph] | X | X | This is the angle correction value after the speed signal from the VDC/TCS/ABS control unit [with VDC system] or ABS actuator and electric unit (control unit) [without VDC system] is converted into the vehicle speed. |
| SPEED OUTPUT [km/h] or [mph] | X | X | This is the angle correction value before the speed signal from the VDC/TCS/ABS control unit [with VDC system] or ABS actuator and electric unit (control unit) [without VDC system] is converted into the vehicle speed. |
| TACHO METER [rpm] | X | X | This is the converted value for the engine speed signal from the ECM. |

# [DI-47] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| W TEMP METER [°C] or [°F] | X | X | This is the converted value for the engine coolant temperature signal from the ECM. |
| FUEL METER [lit.] | X | X | This is the processed value for the signal (resistance value) from the fuel gauge. |
| DISTANCE [km] or [mile] | X | X | This is the calculated value for the speed signal from the VDC/TCS/ABS control unit [with VDC system] or ABS actuator and electric unit (control unit) [without VDC system] and the signal (resistance signal) from the fuel gauge. |

# [DI-47] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| FUEL W/L [ON/OFF] | X | X | Indicates [ON/OFF] condition of low-fuel warning lamp. |
| MIL [ON/OFF] |  | X | Indicates [ON/OFF] condition of malfunction indicator lamp. |

# [DI-48] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| AIR PRES W/L [ON/OFF] |  | X | Indicates [ON/OFF] condition of low tire pressure warning lamp. |
| SEAT BELT W/L*¹ [ON/OFF] |  | X | Indicates [ON/OFF] condition of seat belt warning lamp. |
| BUZZER [ON/OFF] | X | X | Indicates [ON/OFF] condition of buzzer. |
| DOOR W/L [ON/OFF] |  | X | Indicates [ON/OFF] condition of door warning lamp. |
| HI-BEAM IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of high beam indicator. |
| TURN IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of turn indicator. |
| OIL W/L [ON/OFF] |  | X | Indicates [ON/OFF] condition of oil pressure warning lamp. |
| VDC/TCS IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of VDC/TCS OFF indicator lamp. |

# [DI-48] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| ABS W/L [ON/OFF] |  | X | Indicates [ON/OFF] condition of ABS warning lamp. |
| SLIP IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of SLIP indicator lamp. |
| BRAKE W/L*² [ON/OFF] |  | X | Indicates [ON/OFF] condition of brake warning lamp. |
| M RANGE SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of manual mode range switch. |
| NM RANGE SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of except for manual mode range switch. |
| AT SFT UP SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T shift up switch. |
| AT SFT DWN SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T shift down switch. |

# [DI-48] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| AT P MODE SW [ON/OFF] |  | X | Indicates [ON/OFF] condition of A/T power mode switch. |
| AT S MODE SW [ON/OFF] |  | X | Indicates [ON/OFF] condition of A/T snow mode switch. |
| BRAKE SW [ON/OFF] |  | X | Indicates [ON/OFF] condition of brake switch (stop lamp switch). |
| AT-M IND [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T manual mode indicator. |
| AT-M GEAR [5/4/3/2/1] | X | X | Indicates [5/4/3/2/1] condition of A/T manual mode gear position. |
| P RANGE IND ON/OFF | X | X | Indicates [ON/OFF] condition of A/T shift P range indicator. |
| R RANGE IND [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T shift R range indicator. |

# [DI-48] UNIFIED METER AND A/C AMP › CONSULT-III Function (METER A/C AMP) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Monitor item [Unit] | MAIN SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| N RANGE IND [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T shift N range indicator. |
| D RANGE IND [ON/OFF] | X | X | Indicates [ON/OFF] condition of A/T shift D range indicator. |
| AT CHECK W/L [ON/OFF] |  | X | Indicates [ON/OFF] condition of A/T CHECK warning lamp. |
| CRUISE IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of CRUISE indicator. |
| SET IND [ON/OFF] |  | X | Indicates [ON/OFF] condition of SET indicator. |

**NOTE:**
Any monitored item that does not match the vehicle being diagnosed is deleted from the display automatically. *1: It dose not change when fastening or unfastening the passenger seat belt. *2: Monitor keeps indicating “OFF” when brake warning lamp is on by the parking brake operation or low brake fluid level.
