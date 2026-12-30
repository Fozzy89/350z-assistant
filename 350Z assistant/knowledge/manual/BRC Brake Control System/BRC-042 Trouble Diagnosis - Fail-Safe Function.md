# [BRC-42 to BRC-52] TROUBLE DIAGNOSIS — Fail-Safe Function — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-42 to BRC-52 (BRC.pdf pages 42–52), parts group 00004, Revision: 2006 November. Part 1 of 3 of the topic “TROUBLE DIAGNOSIS”.

In this file: Fail-Safe Function (BRC-42); How to Proceed with Diagnosis (BRC-42); Component Parts Location (BRC-45); Schematic (BRC-46); Wiring Diagram — TCS — (BRC-47); Control Unit Input/Output Signal Standard (BRC-51).

# [BRC-42] TROUBLE DIAGNOSIS › Fail-Safe Function › TCS SYSTEM — 2007 350Z service manual, Brake Control System

In case of Throttle Control System trouble, the TCS OFF indicator lamp and SLIP indicator lamp are turned on, and the condition of the vehicle is the same as the condition of vehicles without TCS equipment. In case of trouble to the Throttle Control System, the ABS control continues to operate normally without TCS control.
**CAUTION:**
**If the Fail-Safe function is activated, then perform the self-diagnosis for TCS/ABS control system.**

# [BRC-42] TROUBLE DIAGNOSIS › Fail-Safe Function › ABS, EBD SYSTEM — 2007 350Z service manual, Brake Control System

In case of electrical problems with the ABS, the ABS warning lamp, TCS OFF indicator lamp and SLIP indicator lamp will turn on. In case of electrical problem with the EBD, brake warning lamp, ABS warning lamp, TCS OFF indicator lamp and SLIP indicator lamp will turn on. Simultaneously, the TCS/ABS become one of the following conditions of the Fail-Safe function.
• For ABS trouble, only the EBD is activated and the condition of the vehicle is the same condition of vehicles without TCS/ABS equipment.
    **NOTE:**
    ABS self diagnosis sound may be heard. That is a normal condition because a self diagnosis for “Ignition switch ON” and “The first starting” are being performed.

# [BRC-42] TROUBLE DIAGNOSIS › How to Proceed with Diagnosis › BASIC CONCEPT — 2007 350Z service manual, Brake Control System

• Most important point to perform diagnosis is to understand systems (control and mechanism) in vehicle thoroughly.
• It is also important to clarify customer complaints before inspection. First of all, reproduce symptom, and understand it fully. Ask customer about his/her complaints carefully. In some cases, it will be necessary to check symptom by driving vehicle with customer.
[Figure EFJ0028D.]
    **NOTE:**
    Customers are not professionals. Do not assume “maybe customer means...” or “maybe customer mentioned this symptom”.
• It is essential to check symptoms right from beginning in order to repair a malfunction completely. For an intermittent malfunction, it is important to reproduce symptom based on interview with customer and past examples. Do not perform inspection on ad hoc basis. Most intermittent malfunctions are caused by poor contacts. In this case, it will be effective to shake suspected harness or connector by hand. When repairs are performed without any symptom check, no one can judge if malfunction has actually been eliminated.

# [BRC-42] TROUBLE DIAGNOSIS › How to Proceed with Diagnosis › BASIC CONCEPT (continued) — 2007 350Z service manual, Brake Control System

[Figure SEF233G. Text in the figure: INFO.; CAUSE.]
• After diagnosis, make sure to carry out “erase memory”. Refer to BRC-53, "HOW TO ERASE SELF-DIAGNOSIS RESULTS" .
• For an intermittent malfunction, move harness or harness connector by hand to check poor contact or false open circuit.
• Always read “GI General Information” to confirm general precautions. Refer to GI-3, "General Precautions"

# [BRC-43] TROUBLE DIAGNOSIS [TCS/ABS] › How to Proceed with Diagnosis › DIAGNOSIS FLOWCHART — 2007 350Z service manual, Brake Control System

[Figure SFIA3406E. Text in the figure: Inspection start; Locate trouble area (using diagnostic worksheet); Confirm "PRECAUTIONS" and "For Correct and; Quick Diagnosis".; Perform; “Basic Inspection”.; Do (Does) ABS warning lamp , SLIP; indicator lamp or TCS OFF indicator; lamp light?; YES; Check harness connector between; NO; ABS actuator and electric unit (control; Does “ABS” appear on CONSULT-III display?; unit) and data link connector.; Refer to Gl section.; Perform self-diagnostic procedures.; Perform diagnostic procedure for; symptom.; Check or repair malfunctioning part.; NG; Erase self-diagnostic results, then drive; vehicle more than one minute at 30 km/h; Confirm symptom; (19 MPH) or more.; OK; Perform self-diagnostic procedures again.; Inspection end.]

# [BRC-44] TROUBLE DIAGNOSIS [TCS/ABS] › How to Proceed with Diagnosis › ASKING COMPLAINTS — 2007 350Z service manual, Brake Control System

• Complaints against malfunction vary depending on each person. It is important to clarify customer complaints.
[Figure SBR339B. Text in the figure: KEY POINTS; WHAT; Vehicle mode!; WHEN; Date, Frequencies; WHERE .....; Road conditions; HOW; Operating conditions,; Weather conditions,; Symptoms.]
• Ask customer about what symptoms are present and under what conditions. Use information to reproduce symptom while driving.
• It is also important to use diagnosis sheet so as not to miss information.

# [BRC-44] TROUBLE DIAGNOSIS [TCS/ABS] › How to Proceed with Diagnosis › EXAMPLE OF DIAGNOSIS SHEET — 2007 350Z service manual, Brake Control System

[Figure SFIA3265E. Text in the figure: Customer name MR/MS; Model & Year; VIN; Engine #; Trans.; Mileage; Incident Date; Manuf. Date; In Service Date; Symptoms; Noise and vibration; Warning / Indicator; Firm pedal operation; (from engine compartment); activate; Large stroke pedal; operation; (from axle); TCS does not work; (Rear wheels slip when; ABS does not work; (Wheels lock when; Lack of sense of; accelerating); braking); acceleration; Engine conditions; When starting After starting; Road conditions; Low friction road (SnowGravel Other); Bumps / potholes; Full-acceleration; Driving conditions; High speed cornering; Vehicle speed: Greater than 10 km/h (6 MPH); Vehicle speed: 10 km/h (6 MPH) or less; Vehicle is stopped; Applying brake conditions; Suddenly; Gradually; Other conditions; Operation of electrical equipment; Shift change; Other descriptions.]

# [BRC-45] TROUBLE DIAGNOSIS [TCS/ABS] › Component Parts Location — 2007 350Z service manual, Brake Control System

[Figure SFIA3400E. Text in the figure: [Inst lower driver panel]; TCS; TCS OFF switch; OFF; Rear wheel sensor; Front wheel sensor; [Combination meter]; ABS actuator and; TCS OFF indicator lamp; SLIP indicator lamp; electric unit; (control unit); SLIP; ABS warning lamp; Brake warning lamp.]

# [BRC-46] TROUBLE DIAGNOSIS [TCS/ABS] › Schematic — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0292E. Text read from the wiring diagram (labels only, connections are in the drawing): COMBINATION; TER AND; AMP.; UNIFIED; METER; To CAN system; METE; A/C; 19; SLIP; FUSE; UNIFIED METER CONTROL UNIT; 30; ABS; 29; IGNIIOS SOTITCCH; ON or START; DATA LINE; FUSIBLE; ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT); LINK; SOLENOID VALVE; MOTOR; FR OUT; RLOUT; RR OUT; FL IN; FLUT; 80; FR IN; RL IN; RR IN; STOP LAMP; SWITCH; BATTERY; TCS/ABS; CONTROL; UNNT; 24; illumination; system; TCS OFF SWITCH; FRONT WHEEL; REAR WHEEL; CONNECTOR;
[Wiring diagram TFWT0292E, text continued: SENSOR LH; SENSOR RH; DATA LINK.]

# [BRC-47] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0377E. Text read from the wiring diagram (labels only, connections are in the drawing): BRC-TCS-01; IGNITION SWITCH; ON OR START; BATTERY; IPDM E/R; (INTELLIGENT; POWER; FUSE BLOCK; REFER TO PG-POWER.; 10A; 82; DISTRIBUTION; (J/B); MODULE; ENGINE ROOM); 20; E101; 43; E8; 8C; G/R; R/Y; STOP; LAMP; DEPRESSED; SWITCH; E111; RELEASED; P/L; TO LT-STOP/L; P/B; 29; 17; ABS; ACTUATOR; IGN; AND ELECTRIC; SW; CONTROL; TCS/ABS; UNIT; (CONTROL; UNIT); E51; REFER TO THE FOLLOWING.;
[Wiring diagram TFWT0377E, text continued: 353433; 15; 37; 36; 4241 403938; 14131211109876; 543; -FUSE BLOCK-JUNCTION; 4443; H.S.; 30; 29282726252423222120191817; 16; GY; BOX (J/B).]

# [BRC-48] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — (continued) — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0378E. Text read from the wiring diagram (labels only, connections are in the drawing): BRC-TCS-02; BATTERY; NP; : WITH NAVIGATION SYSTEM OR TELEPHONE; REFER TO PG-POWER.; : WITHOUT NAVIGATION SYSTEM AND TELEPHONE; 30A; SB; R/B; 15; SOLENOID VALVE; MOTOR; ABS; FL; OUT; FR; IN; RL; RR; ACTUATOR; ELECTRIC; AND; UNIT; MOTOR MOT; BATT; (+); MOT; (-); SOL; TCS/ABS; (CONTROL; UNIT); CONTROL; TCS OFF; E51; GND; DDL2; SW; 16; 30; 19; PU; L/Y; E108; 37G;

# [BRC-48] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — (continued) — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0378E, text continued: M15; 38G; R/L; TO LT-ILL; LY; OFF; TCS; (PRESSED); SWITCH; ON; ILLUMINATION; M9; (RELEASED); E12; F3; R/Y; F103; F151; B113; DATA LINK; CONNECTOR; E43; F152; M8; M30; M66; B102; REFER TO THE FOLLOWING.; 1615141312; 1110; JUNCTION (SMJ); -SUPER MULTIPLE; GY; 1413; 12; 10; 29; 28; 27|; 26; 25; 24; 23; 22; 2120;
[Wiring diagram TFWT0378E, text continued: 18; 17.]

# [BRC-49] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — (continued) — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0295E. Text read from the wiring diagram (labels only, connections are in the drawing): BRC-TCS-03; :DATA LINE; FRONT; WHEEL; REAR; SENSOR; LH; RH; E42; E27; G/Y; B/R; LG/B; B/Y; L/B; BR; BR/W; 16; 32; 15; 31; B44; B2; E106; 22; 24; 26; 11; 28; 13; ABS; FR-LH; FR-RH; RR-LH; RR-RH; ACTUATOR; TCS/ABS; AND; ELECTRIC; VB; CONTROL; UNIT; (CONTROL; CAN-H; CAN-L;

# [BRC-49] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — (continued) — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0295E, text continued: 'UNIT); E51; 20; 23; 7G; TO LAN-CAN; E108; M15; 2G; METER; UNIFIED; A/C AMP.; M48; REFER TO THE FOLLOWING.; 10; -SUPER MULTIPLE; 12; 14; 17; 18; 19; H.S.; JUNCTION (SMJ); GY; 14131211; 30; 29282726252423222120191817; 1112; 1415; T5; 1718; 21; 25; 27; 29; 303132.]

# [BRC-50] TROUBLE DIAGNOSIS [TCS/ABS] › Wiring Diagram — TCS — (continued) — 2007 350Z service manual, Brake Control System

[Wiring diagram TFWT0041E. Text read from the wiring diagram (labels only, connections are in the drawing): BRC-TCS-04; BATTERY; IGNITION SWITCH; ON OR START; 10A; (J/B); FUSE BLOCK; REFER TO PG-POWER.; 19; 12; 14; M4; 8A; 2A; 5A; R/W; Y/G; G/Y; 21; 22; BATT; IGN; UNIFIED; METER; AND; (POWER); GND; (COMB METER); X⊥; RX; A/C AMP.; 29; 30; M48; M49; L/OR; R/G; 23; 24; ABS; SLIP; TCS; OFF; COMBINATION; M19;
[Wiring diagram TFWT0041E, text continued: UNIFIED METER CONTROL UNIT; 10; 11; M66; M30; REFER TO THE FOLLOWING.; -FUSE BLOCK-JUNCTION; BOX (J/B); 20; 18; 17; 16; 15; 13; 25; 26; 27; 28; GY; 31; 32; 33; 34; 35; 36; H.S..]

# [BRC-51] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III — 2007 350Z service manual, Brake Control System

**CAUTION:**
**The display shows the control unit calculation data, so a normal value might be displayed even in the event the output circuit (harness) is open or short - circuited.**

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| Monitor item | Display Content | Condition | Reference values for normal operation |
| WHEEL SENSOR | Wheel speed calculated using signals from all four wheel sensors | Vehicle stopped | 0 km/h (0 MPH) |
| WHEEL SENSOR | Wheel speed calculated using signals from all four wheel sensors | While driving (Note 1) | Nearly matches the speedometer display (±10% or less) |
| IN ABS S/V OUT ABS S/V | Operation status of all solenoids | When the actuator solenoid operates or during a fail-safe | ON |
| IN ABS S/V OUT ABS S/V | Operation status of all solenoids | When the actuator relay operates and the actuator solenoid does not operate | OFF |
| STOP LAMP SW | Brake pedal operation | Brake pedal depressed | ON |

# [BRC-51] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| STOP LAMP SW | Brake pedal operation | Brake pedal not depressed | OFF |
| MOTOR RELAY | Motor and motor relay operation status | When the motor relay and motor are operating | ON |
| MOTOR RELAY | Motor and motor relay operation status | When the motor relay and motor are not operating | OFF |
| ACTUATOR RLY | Actuator relay operation status | When the actuator relay is operating | OFF |
| ACTUATOR RLY | Actuator relay operation status | When the actuator relay is not operating | ON |
| EBD WARN LAMP | Brake warning lamp on condition (Note 2) | Brake warning lamp ON | ON |
| EBD WARN LAMP | Brake warning lamp on condition (Note 2) | Brake warning lamp OFF | OFF |
| ABS WARN LAMP | ABS warning lamp on condition (Note 3) | ABS warning lamp ON | ON |

# [BRC-51] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| ABS WARN LAMP | ABS warning lamp on condition (Note 3) | ABS warning lamp OFF | OFF |
| OFF LAMP | TCS OFF indicator lamp on condition (Note 4) | TCS OFF indicator lamp ON | ON |
| OFF LAMP | TCS OFF indicator lamp on condition (Note 4) | TCS OFF indicator lamp OFF | OFF |
| SLIP LAMP | SLIP indicator lamp on condition (Note 5) | SLIP indicator lamp ON | ON |
| SLIP LAMP | SLIP indicator lamp on condition (Note 5) | SLIP indicator lamp OFF | OFF |
| OFF SW | TCS switch ON-OFF status | TCS OFF switch ON (TCS OFF indicator lamp ON) | ON |
| OFF SW | TCS switch ON-OFF status | TCS OFF switch OFF (TCS OFF indicator lamp OFF) | OFF |

# [BRC-51] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| BATTERY VOLT | Battery voltage supplied to TCS/ ABS control unit | Ignition switch ON | 10 - 16 V |
| GEAR | Determined gear shift position from the A/T PNP switch signal | Driving | 1 - 5 • Differs depending on the transmission status. (M/T vehicles are always left in 1.) |
| ENGINE RPM | Engine running | With engine stopped | 0 rpm |
| ENGINE RPM | Engine running | With engine running | Almost in accordance with tachometer display |
| N POSITION SIGNAL | Determined gear shift position from the A/T PNP switch signal (Note 5) | N position | ON |

# [BRC-51] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| N POSITION SIGNAL | Determined gear shift position from the A/T PNP switch signal (Note 5) | Other than N position | OFF |

# [BRC-52] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| Monitor item | Display Content | Condition | Reference values for normal operation |
| P POSITION SIGNAL | Determined gear shift position from the A/T PNP switch signal (Note 6) | P position | ON |
| P POSITION SIGNAL | Determined gear shift position from the A/T PNP switch signal (Note 6) | Other than P position | OFF |
| FAIL SIGNAL | Fail signal status | During TCS fail-safe During ABS fail-safe During EBD fail-safe | ON |
| ACCEL POS SIG | Open/close condition of throttle valve (linked with accelerator pedal). | Accelerator pedal not depressed (ignition switch is ON) | 0 % |
| ACCEL POS SIG | Open/close condition of throttle valve (linked with accelerator pedal). | Depress accelerator pedal (ignition switch is ON) | 0 to 100 % |

# [BRC-52] TROUBLE DIAGNOSIS [TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

Note 1: Confirm tire pressure is normal. Note 2: Serves as EBD warning lamp. Note 3: ON/OFF timing of ABS warning lamp ON: For approximately 1 second after the ignition switch is turned on or when an error is detected. OFF: Approximately 1 second after the ignition switch is turned on (when system is normal). Note 4: ON/OFF timing of TCS OFF indicator lamp ON: For approximately 1 second after the ignition switch is turned on, when an error is detected, or when the TCS OFF switch is on. OFF: Approximately 1 second after the ignition switch is turned on (when system is normal), when TCS OFF switch is off. Note 5: ON/OFF timing of SLIP indicator lamp ON: For approximately 1 second after the ignition switch is turned on or when an error is detected. OFF: Approximately 1 second after the ignition switch is turned on (when system is normal), when TCS function is not operating Flash: When the TCS function is operating during driving. Note 6: A/T models.
