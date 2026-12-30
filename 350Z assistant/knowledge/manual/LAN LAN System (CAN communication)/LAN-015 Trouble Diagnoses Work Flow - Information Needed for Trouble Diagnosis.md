# [LAN-15 to LAN-37] TROUBLE DIAGNOSES WORK FLOW — Information Needed for Trouble Diagnosis — 2007 350Z service manual, LAN System (CAN communication) — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LAN (LAN System (CAN communication)), LAN-15 to LAN-37 (LAN.pdf pages 15–37), parts group 00004, Revision: 2006 November. Part 1 of 2 of the topic “TROUBLE DIAGNOSES WORK FLOW”.

In this file: Information Needed for Trouble Diagnosis (LAN-15); How to Use CAN Communication Signal Chart (LAN-15); Trouble Diagnosis Flow Chart (LAN-16); Trouble Diagnosis Procedure (LAN-17).

# [LAN-15] TROUBLE DIAGNOSES WORK FLOW › Information Needed for Trouble Diagnosis — 2007 350Z service manual, LAN System (CAN communication)

CAN communication system performs trouble diagnosis with the following tools.

| Tool | Usage |
|---|---|
| Interview sheet | For filling in vehicle information and interview with customer. |
| Data sheet | For copying on-board diagnosis data. |
| Diagnosis sheet | For detecting the root cause. (Diagnosis sheet includes system diagram for every CAN system type) |
| ECU list (On the “CAN DIAG SUP- PORT MNTR”) | For checking the condition of control units and the status of CAN communication. |
| SELF-DIAG RESULTS (CONSULT-III) | For checking the condition of control units and the status of CAN communication. |
| CAN DIAG SUPPORT MNTR (CONSULT-III) | For checking the condition of control units and the status of CAN communication. |
| CAN communication signal chart | For converting information received from a customer into CAN communication signal transmission and reception. This information can be used to judge whether a circuit between control units is normal or abnormal. |

# [LAN-15] TROUBLE DIAGNOSES WORK FLOW › Information Needed for Trouble Diagnosis (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Tool | Usage |
|---|---|
| Abbreviation list | For checking abbreviations in CAN communication signal chart and diagnosis sheet. |

# [LAN-15] TROUBLE DIAGNOSES WORK FLOW › How to Use CAN Communication Signal Chart — 2007 350Z service manual, LAN System (CAN communication)

The CAN communication signal chart lists the signals needed for trouble diagnosis. It is useful for detecting the root cause by finding a signal related to the symptom, and by checking transmission and reception unit.
[Figure SKIB8715E. Text in the figure: Example: Tachometer does not move even though the engine rotates.; T:Transmit R: Receive; CM; M&A; STRG; Signal name/Connecting unit; ABS; IPDM-; A/C compressor feedback signal; A/C compressor request signal; Accelerator pedal position signal; Cooling fan motor operation signal; Engine coolant temperature signal I; Engine speed signal; Fuel consumption monitor signal; No communication; Malfunction indicator lamp signal; between; A/C switch signal; ECM and M&A.; Ignition switch signal; Sleep/wake up signal; It indicates that an error occurs between ECM and M&A (Shaded area).; CAN-H, CAN-L; ECM; BCM; DLC; IPDM-E.]

# [LAN-16] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Flow Chart — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1210E. Text in the figure: Receiving vehicle; Interview with customer; • Interview with customer. (Since when? In which condition? What symptoms? etc.); • Check whether or not “U1000” or “U1001” is indicated on self-diagnosis results.; Check vehicle condition; • Check whether or not it is reproduced error.; Check CAN system type; • Check CAN system type with CAN system type specification chart.; Create interview sheet; • Fill in interviewed items from customer on the interview sheet.; • Print out or save CONSULT-III data (SELF-DIAG RESULTS and CAN DIAG; Collect data; SUPPORT MNTR).; • Check the diagnosis result of CAN communication with on-board diagnosis function,; and copy the item on on-board diagnosis copy sheet.; • Print out applicable CAN system type diagnosis sheet.; Create diagnosis sheet; • Make sure that all ECUs are received, referring to “ECU list” on the CAN DIAG; SUPPORT MNTR.; Detect the root cause; • Detect the root cause with diagnosis sheet.; Inspection/Repair/Replacement; • Inspect the root cause and repair or replace the applicable parts..]

# [LAN-17] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › INTERVIEW WITH CUSTOMER — 2007 350Z service manual, LAN System (CAN communication)

Interview with the customer is important to detect the root cause of CAN communication system errors and to understand vehicle condition and symptoms for proper trouble diagnosis. Points in interview
• What: Parts name, system name
• When: Date, Frequency
• Where: Road condition, Place
• In what condition: Driving condition/environment
• Result: Symptom
**NOTE:**
• Check normal units as well as error symptoms.
– Example: Circuit between ECM and the combination meter is judged normal if the customer indicates tachometer functions normally.
• When a CAN communication system error is present, multiple control units may malfunction or go into fail-safe mode.
• Indication of the combination meter is important to detect the root cause because it is the most obvious from the customer, and it performs CAN communication with many units.

# [LAN-17] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › INTERVIEW WITH CUSTOMER (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8717E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: while driving.; The tachometer moves; 100; 120; km/h; 140; x1000r/min; PS; 160; 180; ABS; 4WD; The shift position is; Warning lamps turn ON.; not indicated.; not move while driving.; The speedometer does.]

# [LAN-18] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › INSPECTION OF VEHICLE CONDITION — 2007 350Z service manual, LAN System (CAN communication)

• Check whether or not “U1000” or “U1001” is indicated on “SELF-DIAG RESULTS” by CONSULT-III.
    **NOTE:**
    Root cause cannot be detected using the procedure in this section if “U1000” or “U1001” is not indicated.
• Check whether the symptom is reproduced or not.
    **NOTE:**
    • Never turn the ignition switch OFF or disconnect the battery cable while the reproducing the error. The error may temporarily correct itself, making it difficult to determine the root cause.
    • The procedures for present errors differ from the procedures for past errors. Refer to LAN-25, "DETECT THE ROOT CAUSE" .

# [LAN-19] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CHECK OF CAN SYSTEM TYPE (HOW TO USE CAN SYSTEM TYPE SPECIFICATION CHART) — 2007 350Z service manual, LAN System (CAN communication)

Determine CAN system type based on vehicle equipment. Then choose the correct diagnosis sheet.
**NOTE:**
There are two styles for CAN system type specification charts. Depending on the number of available system types, either style A or style B may be used.
**CAN System Type Specification Chart (Style A)**
**NOTE:**
CAN system type is easily checked with the vehicle equipment identification information shown in the chart.

# [LAN-19] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style A) (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8888E. Text in the figure: Vehicle is equipped as follows: Wagon, AWD, VQ35DE, CVT, VDC, and Intelligent Key system. (; Example:; shows an example of CAN; system type.); CAN System Specification Chart; Determine CAN system type from the following specification chart. Then choose the correct diagnosis sheet.; Body type; Wagon; Check the vehicle; Axle; 2WD; AWD; equipment with the; Engine; QR25DE; VQ35DE; vehicle identification; A/T; number plate.; Transmission; CVT; Brake control; ABS; VDC; Intelligent Key system; equipment.; CAN system type; The number indicates the; Diagnosis sheet; (XX-XX); CAN system type of the; CAN communication; vehicle.; XX-XX. “TYPE 1/TYPE 2”; XX-XX. “TYPE 3/TYPE 4”; XX-XX. “TYPE 5/TYPE 6”; signal chart; ×: Applicable; VEHICLE EQUIPMENT IDENTIFICATION INFORMATION; NOTE:; Check CAN system type from the vehicle shape and equipment.; With VDC; With Intelligent Key system; In the above example,; • Checking VDC OFF switch;

# [LAN-19] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style A) (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8888E, text continued: leads to judge whether or; not VDC is equipped.; Checking the ignition knob; not Intelligent Key system; is equipped.; VDC OFF switch; Ignition knob; For the above case, CAN system type is “6”.]

# [LAN-20] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style B) — 2007 350Z service manual, LAN System (CAN communication)

**NOTE:**
CAN system type is easily checked with the vehicle equipment identification information shown in the chart.

# [LAN-20] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style B) (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8889E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Example:; Vehicle is equipped as follows: Sedan, 2WD, MR20DE, CVT, ABS, Active AFS, Intelligent Key system, Navigation system and; Automatic drive positioner.; shows an example of CAN system type.); CAN System Specification Chart; Refer to the specification as shown in the chart.; Body type; Sedan; Axle; 2WD; AWD; Check the vehicle equipment with; Engine; HR15DE; MR20DE; the vehicle identification number; Transmission; A/T; CVT; plate.; Brake control; ABS; Check the vehicle equipment.; XX-XX.SPECIFICATION.; XX-XX.SPECIEICATION.; Specification chart; CHAELA; Select the applicable vehicle equipment.; X: Applicable; Refer to the specification chart.; SPECIFICATION CHART B; Determine CAN system type from the following specification chart. Then choose the correct diagnosis sheet.; Active AFS;

# [LAN-20] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style B) (continued) — 2007 350Z service manual, LAN System (CAN communication)

Intelligent Key system; Navigation system; Automatic drive positioner; CAN system type; The number indicates the CAN; Diagnosis sheet; XX:; XX; system type of the vehicle.; CAN communication signal chart; XX:XX.TYEE.S/TYPE.; 15/1YRE.15/TYPE 18/YEE.17/;

# [LAN-20] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CAN System Type Specification Chart (Style B) (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8889E, text continued: x: Applicable; VEHICLE EQUIPMENT IDENTIFICATION INFORMATION; NOTE:; Check CAN system type from the vehicle shape and equipment.; With active AFS; With Intelligent Key system; Bending; In the above example,; lamp; • Checking Xenon bulb and bending lamp lead to; judge whether or not Active AFS is equipped.; Xenon bulb; Ignition knob; • Checking the ignition knob leads to judge whether; or not Intelligent Key system is equipped.; With navigation system; With automatic drive positioner; Checking display and multifunction switch lead to; Display; judge whether or not Navigation system is; Seat memory switch; equipped.; • Checking seat memory switch leads to judge; whether or not Automatic drive positioner is; Multifunction switch; SKIB8191J.]

# [LAN-21] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CREATE INTERVIEW SHEET — 2007 350Z service manual, LAN System (CAN communication)

Fill out the symptom described by the customer, vehicle condition, and CAN system type on the interview sheet.
**Interview Sheet (Example)**

# [LAN-21] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CREATE INTERVIEW SHEET › Interview Sheet (Example) (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1211E. Text in the figure: CAN Communication System Diagnosis Interview Sheet; Date received:; 3, Feb. 2005; Type:; DBA-KG11; VIN No.:; KG11-005040; Model:; BDRARGZ397EDA-E-J-; First registration:; 10, Jan. 2005; Mileage:; 621; CAN system type:; Type 19; Symptom (Results from interview with customer); •Headlamps suddenly turn ON while driving the vehicle.; •The engine does not restart after stopping the vehicle and turning the ignition; switch OFF.; •The cooling fan continues rotating while turning the ignition switch ON.; Condition at inspection; Error Symptom:; Present/ Past; The engine does not start.; While turning the ignition switch ON,; • The headlamps (Lo) turn ON, and the cooling fan continues rotating.; • The interior lamp does not turn ON.; On CONSULT-III screen,; • IPDM E/R is not indicated on SELECT SYSTEM.; • ENGINE: U1001; • BCM, ADAPTIVE LIGHT: U1000.]

# [LAN-22] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › COLLECT DATA › Collect CONSULT-III Data — 2007 350Z service manual, LAN System (CAN communication)

Print out or save the following CONSULT-III data.
• SELF-DIAG RESULTS
• CAN DIAG SUPPORT MNTR (“ECU list” included)
**NOTE:**
Some items may not be needed depending on CAN system type of vehicle.
[Figure PKID1212E. Text in the figure: (Example); Saved Date; System; AV; A-BAG; P/#; Vehicle into; Customer; PRSNT; PAST; Vehicle Nane : INFINITI G35; Market; Ares; NAM; North Anerice; Model Year; :2007; Print Date; 2006/10/04 17:49:34; &A; ECM; Courtry; : U.S.A.; Worker; STRG; CAN1; CAN2; CAN DIAG SUPPORT MNTR; ABS; BCM; CAN_M max=4.2V; CAN_Hmin=2.4V; AVI CNU; CAN_L min=0.9V; Esttery(V)11.SV; OH; ECU list; CAN; AV communication; WVD, ABS, POM-E, AV, BCM, TCM, A-BAG, M S A, ECM; IPDM-E; TCM; 4WD; AV&NAVICAU, AUDIO; OK;

# [LAN-22] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › COLLECT DATA › Collect CONSULT-III Data (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1212E, text continued: JOK; DIO; 1/4; 2/4; 3/4; 4/4; C RESULTS; TIME; DTC RESULTS; P/屏; Vshicle Intg; ENGINE; Vehicle Name : INFINITI G35; Mariet; 2007; 2006/10/04 17:52:04; is detected.; esting may be; No DTC is detected.; Further te sting may be; Area; North Americt; : USA; required.; All DTC Reading; TRANSMISSION; ALL MODE AWD/4WD; MANU MODE; VOLTAGE[ABNORMAL]; C1109:BATTERY; C1203:ABS SYSTEM; IPDM E/R; AIR BAG; Further testing may be; C1107: FR RH SENSOR-2; MULTI AV; METER/M&A; C1115:ABS; SENSOR[ABNORMAL; SIGNAL]; 1/2; 2/2; SELF-DIAG RESULTS.]

# [LAN-23] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › COLLECT DATA › Create On-board Diagnosis Copy Sheet — 2007 350Z service manual, LAN System (CAN communication)

Display the trouble diagnosis result of CAN communication with the on-board diagnosis function on the vehicle monitor, etc. Copy them on the on-board diagnosis copy sheet.
**NOTE:**
For some models, CAN communication diagnosis result is received from the vehicle monitor. (CONSULT-III is not available.)

# [LAN-23] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › COLLECT DATA › Create On-board Diagnosis Copy Sheet (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8722E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Example: Copy the diagnosis result of CAN communication from the vehicle monitor.; Vehicle monitor indication; CAN DIAG SUPPORT MONITOR; CAN_COMM; OK; Delete; CAN_CIRC_1; CAN_CIRC_2; UNKWN; CAN_CIRC_3; CAN_CIRC_5; CAN_CIRC_4; CAN_CIRC_6; CAN_CIRC_8; CAN_CIRC_7; CAN_CIRC_9; Copy; Vehicle monitor (Display control unit) CAN DIAG SUPPORT MONITOR copy sheet; Indication item; Vehicle monitor; (Diagnosis item); Result indicated; Error counter; (Receive diagnosis of Unified meter; (Initial diagnosis); and A/C amp.); (Transmit diagnosis); Not available; (Receive diagnosis of BCM); (Receive diagnosis of IPDM E/R); (Receive diagnosis of ECM); Result indicated: Fill in the indication (OK, NG or UNKWN).; Error counter: Fill in the indicated number..]

# [LAN-24] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CREATE DIAGNOSIS SHEET — 2007 350Z service manual, LAN System (CAN communication)

**NOTE:**
Be sure to use the diagnosis sheet for the correct CAN system type.
**Print Diagnosis Sheet**
Print the diagnosis sheet for the applicable CAN system type.
**Check Collected Data**
Make sure that all ECUs are received, referring to “ECU list”.
• For abbreviations, refer to LAN-41, "Abbreviation List" .

# [LAN-24] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CREATE DIAGNOSIS SHEET › Check Collected Data (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1213E. Text in the figure: Unit names are indicated; CAN-H and CAN-L are described with one line.; by abbreviations.; Used for detecting; root cause.; ECM; AFS; AV; BCM; DLC; EPS; I-KEY; M&A; STRG; ADP; ABS; TCM; IPDM-E; < Checklist >; ▲ : Diag on CAN unit; Item; Check box; Possible root cause; indicates Diag on; CAN unit.; Inspection result; IPDM-E↑; ▲ indicates Diag on CAN unit.; Fill out possible root cause and inspection result.; Make sure that all ECUs are received, referring to “ECU list”.; CAN DIAG SUPPORT MNTR; CAN1; CAN2; CAN_H max=4.4V; CAN_H min=2.3V; PRSNT; PAST; CAN_L max=3.1V; TRANSMIT DIAG; OK; CAN_L min=1.0V; Battery(V)11.7V; BCM/SEC; CAN; ECU list;

# [LAN-24] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › CREATE DIAGNOSIS SHEET › Check Collected Data (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1213E, text continued: ABS, IPDM-E, AV, BCM, TCM, M&A, ECM, EPS, AFS, I-KEY, ADP; METER/M&A; HVAC; IPDM E/R; TIRE-P; INITIAL DIAG.]

# [LAN-25] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE — 2007 350Z service manual, LAN System (CAN communication)

Identify the root cause using the created diagnosis sheet. Identifying the root cause
• Draw a line on the diagnosis sheet to indicate the possible cause. Narrow the search.
    **NOTE:**
    • Color-code when drawing lines.
    • Do not draw a line onto a existing line.
• Drawing a line is not necessary if the circuit is shorted. Refer to LAN-32, "Present Error — Short Circuit — " , LAN-39, "Past Error — Short Circuit —" .
Refer to the following for details of the trouble diagnosis procedure.
• LAN-26, "Present Error — Open Circuit —"
• LAN-32, "Present Error — Short Circuit —"
• LAN-33, "Past Error — Open Circuit —"
• LAN-39, "Past Error — Short Circuit —"
**NOTE:**
When the root cause appears to be a branch line or short circuit, be sure to check the control unit as well as the communication line.

# [LAN-26] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — — 2007 350Z service manual, LAN System (CAN communication)

Identify the error circuit using information from the “CAN DIAG SUPPORT MNTR” (“ECU list” included).
1. ECU list: Check the items indicated in “ECU list”. Draw a line on the diagnosis sheet to indicate the error circuit.
    **NOTE:**
    CAN communication line has no error if units other than Diag on CAN units are indicated. An error may be on the power supply of the control unit, DDL1 line or DDL2 line.
a. “TCM” which is Diag on CAN unit, is not indicated on “ECU list”. This indicates that DLC is not receiving a signal from TCM. Draw a line to indicate an error between DLC and TCM (line 1-a in the figure).
    **NOTE:**
    • Diag on CAN units are not indicated on the “ECU list” when the CAN line between Diag on CAN unit and the data link connector is open.
    • For a description of Diag on CAN, refer to LAN-6, "Diag on CAN" .

(NOT THE END: step 2 and the rest are on [LAN-26]. Search for them before giving this procedure.)

# [LAN-26] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1214E. Text in the figure: (Example); CAN DIAG SUPPORT MNTR; CAN1; CAN2; IPDM-E; CAN_H min=1.0V; CAN_H max=4.3V; PRSNT; PAST; CAN_L max=3.1V; TRANSMIT DIAG; OK; CAN_L min=0.6V; ECM; Battery(V)11.7V; BCM/SEC; CAN; AV; ECU list; ABS, IPDM-E, AV, BCM, M&A, ECM, EPS, AFS, I-KEY, ADP; METER/M&A; HVAC; 1-a; AFS; BCM; DLC; EPS; I-KEY; M&A; STRG; ADP; ABS; TCM; : Diag on CAN unit.]

# [LAN-27] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

2. CAN DIAG SUPPORT MNTR: Check each item on “CAN DIAG SUPPORT MNTR”. Draw a line on the diagnosis sheet to indicate the error circuit.
a. Reception item of “ECM”: On “TCM”, “UNKWN” is indicated. This means ECM cannot receive the signal from TCM. Draw a line to indicate an error between ECM and TCM (line 2-a in the figure).
    **NOTE:**
    If “UNKWN” is indicated on “TRANSMIT DIAG”, then the control unit cannot transmit CAN communication signal to each unit. Draw a line between the control unit and the splice.
b. Reception item of “AFS”: On “TCM”, “UNKWN” is indicated. This means AFS cannot receive the signal from TCM. Draw a line to indicate an error between AFS and TCM (line 2-b in the figure).
c. Reception item of “AV”: “UNKWN” is not indicated. This indicates normal communication between AV and its receiving units. Do not draw any line.

# [LAN-27] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1215E. Text in the figure: (Example); ECM; AFS; AV; PRSNT; PAST; PRSNT PAST; TRANSMIT DIAG; OK; VDC/TCS/ABS; METER/M&A; OKL; _OK; BCM/SEC; ITCM; UNKWN; ICC; STRG; HVAC; EPS; IPDM E/R; TIRE-P; e4WD; AWD/4WD; 2-a; 2-b; BCM; DLC; ADP; ABS; TCM; I-KEY; M&A; IPDM-E; ▲ : Diag on CAN unit.]

# [LAN-28] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

d. Reception item of “BCM”: On “TCM”, “UNKWN” is indicated. This means BCM cannot receive the signal from TCM. Draw a line to indicate an error between BCM and TCM (line 2-d in the figure).
e. Reception item of “EPS” and “I-KEY”: “UNKWN” is not indicated. This indicates normal communication between EPS and I-KEY and their receiving units. Do not draw any line.
    **NOTE:**
    On CAN DIAG SUPPORT MNTR (without PAST), “UNKWN” is indicated even though the item is not used in the trouble diagnosis. For the details of each item on CAN diagnostic support monitor, refer to LAN-44, "CAN Diagnostic Support Monitor" .
[Figure PKID1216E. Text in the figure: (Example); BCM; EPS; I-KEY; PAST; TRANSMIT DIAG; PRSNT; OK; ECM; METER/M&A; _OK; VDC/TCS/ABS; TCM; UNKWN; BCM/SEC; MULTI AV; IPDM E/R; 2-d; AFS; AV; DLC; M&A; STRG; ADP; ABS; IPDM-E; ▲ : Diag on CAN unit.]

(NOT THE END: step f and the rest are on [LAN-29]. Search for them before giving this procedure.)

# [LAN-29] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

(Steps up to e come before this, on [LAN-28].)

f. Reception item of “M&A”: On “TCM”, “UNKWN” is indicated. This means M&A cannot receive the signal from TCM. Draw a line to indicate an error between M&A and TCM (line 2-f in the figure).
g. Reception item of “ADP”: On “TCM”, “UNKWN” is indicated. This means ADP cannot receive the signal from TCM. Draw a line to indicate an error between ADP and TCM (line 2-g in the figure).
h. Reception item of “ABS”: “UNKWN” is not indicated. This indicates normal communication between ABS and its receiving units. Do not draw any line.

# [LAN-29] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1217E. Text in the figure: (Example); M&A; ADP; ABS; PRSNT; PAST; TRANSMIT DIAG; OK; INITIAL DIAG; ECM; OK_; _OK; METER/M&A; TCM; UNKWN; BCM/SEC; QK_; VDC/TCS/ABS; IPDM E/R; DISPLAY; I-KEY; EPS; AWD/4WD; e4WD; ICC; LANE KEEP; TIRE-P; 2-f; 2-g; AFS; AV; BCM; DLC; STRG; IPDM-E; ▲ : Diag on CAN unit.]

# [LAN-30] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

i. Reception item of “IPDM-E”: “UNKWN” is not indicated. This indicates normal communication between IPDM-E and its receiving units. Do not draw any line.
3. Based on information received from “CAN DIAG SUPPORT MNTR”, place a check mark on the known good CAN communication line between ECM and IPDM-E.
a. Through the previous procedure, the circuit between ADP splice and TCM has the most amount of lines (shade 3-a in the figure).
b. Place a check mark on the known good lines to establish the error circuit. Reception item of “IPDM-E”: On “ECM”, “OK” is indicated. IPDM-E communicates normally with ECM. Put a check mark on the normal circuit between ECM and IPDM-E (check mark 3-b in the figure).
[Figure PKID1218E. Text in the figure: (Example); IPDM-E; PRSNT; PAST; TRANSMIT DIAG; OK; ECM; BCM/SEC; ////:3-a; :3-b; AFS; AV; BCM; DLC; EPS; I-KEY; M&A; STRG; ADP; ABS; TCM; ▲ : Diag on CAN unit.]

(NOT THE END: step 4 and the rest are on [LAN-31]. Search for them before giving this procedure.)

# [LAN-31] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

(Steps 1 to 3 come before this, on [LAN-30].)

4. Through the above procedure, the error is detected in the TCM branch line (shaded in the figure).
    **NOTE:**
    For abbreviations, refer to LAN-41, "Abbreviation List" .
5. Perform the inspection for the detected error circuit. For the inspection procedure, refer to LAN-65, "Malfunction Area Chart" .
[Figure PKID1219E. Text in the figure: (Example); ECM; AFS; AV; BCM; DLC; EPS; M&A; STRG; ADP; ABS; TCM; IPDM-E; I-KEY; ▲ : Diag on CAN unit; < Checklist >; Item; Check box; Possible root cause; · Error between TCM and splice.; · Error in TCM.; I-KEY^; Inspection result; N-IDC; IPDM-E^.]

# [LAN-32] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Short Circuit — — 2007 350Z service manual, LAN System (CAN communication)

When the symptoms listed below exist, a short circuit of the CAN communication line is a possible cause.
**Received data**

| Item (CONSULT-III) | Indication |
|---|---|
| ECU list (on the CAN DIAG SUPPORT MNTR) | All Diag on CAN units are not indicated. |
| CAN DIAG SUPPORT MNTR | “UNKWN” is indicated under “TRANSMIT DIAG” and most reception items. |

**Error symptom**
• Most the units connected to the CAN communication system go into fail-safe mode or are deactivated.
**Inspection procedure**
• Refer to LAN-65, "Malfunction Area Chart" .

# [LAN-32] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Present Error — Short Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1220E. Text in the figure: (Example); CAN DIAG SUPPORT MNTR; CAN1; CAN2; CAN_H max=4.3V; ECM; CAN_H min=1.0V; i PRSNT; PAST; CAN_L max=3.1V; TRANSMIT DIAG; UNKWN; CAN_L min=0.6V; VDC/TCS/ABS; Battery(V)11.7V; METER/M&A; CAN; BCM/SEC; ECU list; ICC; HVAC; All Diag on CAN units; TCM; EPS; are not indicated.; ABS, ECM; IPDM E/R; e4WD; ABS; AWD/4WD; PRSNT; INITIAL DIAG; NG; “UNKWN” is indicated under most reception items of CAN DIAG SUPPORT MNTR..]

# [LAN-33] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — — 2007 350Z service manual, LAN System (CAN communication)

Review CAN communication signal chart based on information received from the interview with the customer and on past error information from SELF-DIAG RESULTS and CAN DIAG SUPPORT MNTR.
1. SELF-DIAG RESULTS: Inspect the control units indicating “U1000” or “U1001” on SELF-DIAG RESULTS.
[Figure PKID1221E. Text in the figure: ALL DTC READING; DTC RESULTS; TIME; ABS; BCM; U1000 : CAN COMM; No DTC is detected.; CIRCUIT; Further testing may be; required.; IPDM E/R; TRANSMISSION; MULTI AV; METER; EPS; AUTO DRIVE POS.; PAST; ENGINE; U1001 : CAN COMM; 1t; ADAPTIVE LIGHT; INTELLIGENT KEY.]

(NOT THE END: step 2 and the rest are on [LAN-34]. Search for them before giving this procedure.)

# [LAN-34] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

(Step 1 comes before this, on [LAN-33].)

2. CAN DIAG SUPPORT MNTR (with PAST): Check the CAN DIAG SUPPORT MNTR (with PAST) of units indicating “U1000” or “U1001” on SELF-DIAG RESULTS. Draw a line on the diagnosis sheet to indicate the possible error circuit.
    **NOTE:**
    For the details of each indication on CAN DIAG SUPPORT MNTR, refer to LAN-44, "CAN Diagnostic Support Monitor" .
a. Reception item of “ECM”: “VDC/TCS/ABS”, “3” is indicated in the “PAST”. This means ECM could not receive the signal from ABS in the past. Draw a line between ECM and ABS (line 2-a in the figure).
b. Reception item of “M&A”: “VDC/TCS/ABS”, “3” is indicated in the “PAST”. This means M&A could not receive the signal from ABS in the past. Draw a line between M&A and ABS (line 2-b in the figure).

(NOT THE END: step c and the rest are on [LAN-34]. Search for them before giving this procedure.)

# [LAN-34] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

(Steps up to b come before this, on [LAN-34].)

c. Reception item of “TCM”: “VDC/TCS/ABS”, “3” is indicated in the “PAST”. This means TCM could not receive the signal from ABS in the past. Draw a line between TCM and ABS (line 2-c in the figure).
[Figure PKID1222E. Text in the figure: (Example); ECM; M&A; TCM; PRSNT PAST; OK; IVDC/TCS/ABS; TRANSMIT DIAG; OK_; METER/M&A; VDC/TCS/ABS; _OK_; BCM/SEC; ICC; HVAC; IPDM E/R; e4WD; EPS; DISPLAY; AWD/4WD; I-KEY; LANE KEEP; TIRE-P; -2-a; 2-b-; -2-c; AFS; AV; BCM; DLC; STRG; ADP; ABS; IPDM-E; : Diag on CAN unit.]

# [LAN-35] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

3. CAN DIAG SUPPORT MNTR (without PAST): Check the CAN DIAG SUPPORT MNTR (without PAST) of units indicating “U1000” or “U1001” on SELF-DIAG RESULTS. Draw a line on the diagnosis sheet to indicate the possible error circuit.
    **NOTE:**
    • While an error occurred in the past according to SELF-DIAG RESULTS, it is unclear which signal is not received. Assume that errors were detected from all reception items.
    • Draw a single line among the unit and all reception items. (Work flow differs from CAN DIAG SUPPORT MNTR (with PAST).)
a. Reception item of “EPS”: Assume that the unit could not receive the signals from ECM, ABS, and M&A. Draw a line among EPS, ECM, ABS, and M&A (line 3-a in the figure).
b. Reception item of “ABS”: Assume that the unit could not receive the signal from ECM. Draw a line between ABS and ECM (line 3-b in the figure).

(NOT THE END: step 4 and the rest are on [LAN-35]. Search for them before giving this procedure.)

# [LAN-35] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure PKID1223E. Text in the figure: (Example); EPS; ABS; PRSNT; PAST; TRANSMIT DIAG; OK; INITIAL DIAG; EČM; IRANSMIT DIAG _ _OK; VDC/TCS/ABS; ECM; METER/M&A; QK; 3-b; 3-a; AFS; AV; BCM; DLC; I-KEY; M&A; STRG; ADP; TCM; IPDM-E; ▲ : Diag on CAN unit.]

# [LAN-36] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

4. Search for the possible cause using CAN communication signal chart using information from the interview with the customer.
    **NOTE:**
    For the details of CAN communication signal, refer to LAN-49, "CAN Communication Signal Chart" .
a. ABS warning lamp turned ON and speedometer did not move: This means that “ABS warning lamp signal” and “Vehicle speed signal” could not communicate between M&A and ABS (4-a in the figure).
b. The tachometer moved normally: This means that “Engine speed signal” could communicate normally between ECM and M&A (4-b in the figure).

# [LAN-36] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8895E. Text in the figure: (Example); First registration:; 28, Jan. 2005; CAN system type:; Type 20; Symptom (Results from interview with customer); While driving,; • ABS warning lamp turned ON.; • Speedometer did not move.; • Tachometer moved normally.; CAN Communication Signal Chart; I-KEY°3; STRG; T: Transmit R: Receive; IPDM-E; Signal name/Connecting unit; ECM; AFS*1; A2; BCM; EPS; M&A; ADP*4; ABS; TCM; A/C compressor request signal; Accelerator pedal position signal; Closed throttle position signal; Cooling fan speed request signal; trol signal; Engine and CVT integrated con-; nal; Engine coolant temperature sig-; 4-b I Engine speed signal; Engine status signal; Fuel consumption monitor signal; MI signal; Wide open throttle position signal; ABS warning lamp signal; Brake warning lamp signal; 4-a; Steering angle sensor signal; Vehicle speed signal; Input shaft revolution signal; Output shaft revolution signal;

# [LAN-36] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8895E, text continued: R5; R*6; Shift position indicator signal; Second position indicator signal; Front wiper stop position signal; High beam status signal; Low beam status signal.]

# [LAN-37] TROUBLE DIAGNOSES WORK FLOW [CAN FUNDAMENTAL] › Trouble Diagnosis Procedure › DETECT THE ROOT CAUSE › Past Error — Open Circuit — (continued) — 2007 350Z service manual, LAN System (CAN communication)

5. Fill out the diagnosis sheet based on information from step 4.
a. The ABS warning lamp turned ON and speedometer did not move: Assume that a possible cause is no communication between M&A and ABS. Draw a line between M&A and ABS. (Line 5-a in the figure).
b. The tachometer moved normally: Put check marks between ECM and M&A. The circuit between ECM and M&A is functioning properly (check marks 5-b in the figure).
[Figure SKIB8735E. Text in the figure: (Example); √:5-b; 5-a; ECM; AFS; AV; BCM; DLC; EPS; I-KEY; M&A; STRG; ADP; ABS; TCM; IPDM-E; :Diag on CAN unit.]
