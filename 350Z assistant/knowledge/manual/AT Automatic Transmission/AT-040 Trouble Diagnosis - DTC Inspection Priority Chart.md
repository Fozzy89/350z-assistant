# [AT-40 to AT-46] TROUBLE DIAGNOSIS — DTC Inspection Priority Chart — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-40 to AT-46 (AT.pdf pages 40–46), parts group 00004, Revision: 2006 November. Part 1 of 9 of the topic “TROUBLE DIAGNOSIS”.

In this file: DTC Inspection Priority Chart (AT-40); Fail-safe (AT-40); How to Perform Trouble Diagnosis for Quick and Accurate Repair (AT-42).

# [AT-40] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart — 2007 350Z service manual, Automatic Transmission

If some DTCs are displayed at the same time, perform inspections one by one based on the following priority chart.
**NOTE:**
**If DTC “U1000 CAN COMM CIRCUIT” is displayed with other DTCs, first perform the trouble diagnosis for “DTC U1000 CAN COMMUNICATION LINE”. Refer to AT-94 .**

| Priority | Detected items (DTC) |
|---|---|
| 1 | U1000 CAN communication line |
| 2 | Except above |

# [AT-40] TROUBLE DIAGNOSIS › Fail-safe — 2007 350Z service manual, Automatic Transmission

The TCM has an electrical fail-safe mode. This mode makes it possible to operate even if there is a an error in a main electronic control input/output signal circuit. In fail-safe mode, even if the selector lever is “D” or “M” mode, the A/T is fixed in 2nd, 4th or 5th (depending on the breakdown position), so the customer should feel “slipping” or “poor acceleration”. Even when the electronic circuits are normal, under special conditions (for example, when slamming on the brake with the wheels spinning drastically and stopping the tire rotation), the A/T can go into fail-safe mode. If this happens, switch OFF the ignition switch for 10 seconds, then switch it ON again to return to the normal shift pattern. Therefore, the customer's vehicle has returned to normal, so handle according to the AT-43, "WORK FLOW" .

# [AT-40] TROUBLE DIAGNOSIS › Fail-safe › FAIL-SAFE FUNCTION — 2007 350Z service manual, Automatic Transmission

If any malfunction occurs in a sensor or solenoid, this function controls the A/T to mark driving possible.
**Vehicle Speed Sensor A/T**
Signals are input from two systems - from vehicle speed sensor A/T (revolution sensor) installed on the A/T and from combination meter so normal driving is possible even if there is a malfunction in one of the systems. And if vehicle speed sensor A/T (revolution sensor) has unusual cases, 5th gear and manual mode are prohibited.

# [AT-40] TROUBLE DIAGNOSIS › Fail-safe › FAIL-SAFE FUNCTION › Accelerator Pedal Position Sensor — 2007 350Z service manual, Automatic Transmission

If there is a malfunction in one of the systems, the accelerator opening angle is controlled by ECM according to a pre-determined accelerator angle to make driving possible. And if there are malfunctions in tow systems, the engine speed is fixed by ECM to a pre-determined engine speed to make driving possible.
**Throttle Position Sensor**
If there is a malfunction in one of the systems, the accelerator opening angle is controlled by ECM according to a pre-determined accelerator angle to make driving possible. And if there are malfunctions in tow systems, the accelerator opening angle is controlled by the idle signal sent from the ECM which is based on input indicating either idle condition or off-idle condition (pre-determined accelerator opening) in order to make driving possible.

# [AT-40] TROUBLE DIAGNOSIS › Fail-safe › PNP Switch — 2007 350Z service manual, Automatic Transmission

In the unlikely event that a malfunction signal enters the TCM, the position indicator is switched OFF, the starter relay is switched OFF (starter starting is disabled), the back-up lamp relay switched OFF (back-up lamp is OFF) and the position is fixed to the “D” position to make driving possible.
**Starter Relay**
The starter relay is switched OFF. (Starter starting is disabled.)

# [AT-41] TROUBLE DIAGNOSIS › Fail-safe › PNP Switch › A/T Interlock — 2007 350Z service manual, Automatic Transmission

• If there is an A/T interlock judgment malfunction, the transmission is fixed in 2nd gear to make driving possible.
    **NOTE:**
    **When the vehicle is driven fixed in 2nd gear a turbine revolution sensor malfunction is displayed, but this is not a turbine revolution sensor malfunction.**
• When interlock is detected at the 3rd gear or more, it is locked at the 2nd gear.

# [AT-41] TROUBLE DIAGNOSIS › Fail-safe › PNP Switch › A/T 1st Engine Braking — 2007 350Z service manual, Automatic Transmission

When there is an A/T first gear engine brake judgment malfunction, the low coast brake solenoid is switched OFF to avoid the engine brake operation.
**Line Pressure Solenoid**
The solenoid is switched OFF and the line pressure is set to the maximum hydraulic pressure to make driving possible.
**Torque Converter Clutch Solenoid**
The solenoid is switched OFF to release the lock-up.
**Low Coast Brake Solenoid**
When a malfunction (electrical or functional) occurs, in order to make driving possible, if the solenoid is ON, the A/T is held in 2nd gear; if the solenoid is OFF, the A/T is held in 4th gear. (Engine brake is not applied in 1st and 2nd gear.)

# [AT-41] TROUBLE DIAGNOSIS › Fail-safe › PNP Switch › Input Clutch Solenoid — 2007 350Z service manual, Automatic Transmission

If a malfunction (electrical or functional) occurs with the solenoid either ON or OFF, the A/T is held in 4th gear to make driving possible.
**Direct Clutch Solenoid**
If a malfunction (electrical or functional) occurs with the solenoid either ON or OFF, the A/T is held in 4th gear to make driving possible.
**Front Brake Solenoid**
If a malfunction (electrical or functional) occurs with the solenoid ON, in order to make driving possible, the A/ T is held in 5th gear; if the solenoid is OFF, 4th gear.

# [AT-41] TROUBLE DIAGNOSIS › Fail-safe › PNP Switch › High and Low Reverse Clutch Solenoid — 2007 350Z service manual, Automatic Transmission

If a malfunction (electrical or functional) occurs with the solenoid either ON or OFF, the A/T is held in 4th gear to make driving possible.
**Turbine Revolution Sensor 1 or 2**
The control is the same as if there were no turbine revolution sensors, 5th gear and manual mode are prohibited.

# [AT-42] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › INTRODUCTION — 2007 350Z service manual, Automatic Transmission

The TCM receives a signal from the vehicle speed sensor, accelerator pedal position sensor (throttle position sensor) or PNP switch and provides shift control or lock-up control via A/T solenoid valves. The TCM also communicates with the ECM by means of a signal sent from sensing elements used with the OBD-related parts of the A/T system for malfunction-diagnostic purposes. The TCM is capable of diagnosing malfunctioning parts while the ECM can store malfunctions in its memory. Input and output signals must always be correct and stable in the operation of the A/T system. The A/T system must be in good operating condition and be free of valve seizure, solenoid valve malfunction, etc.
[Figure SAT631IB. Text in the figure: Sensors; TCM; ECM; Solenoid valves.]

# [AT-42] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › INTRODUCTION (continued) — 2007 350Z service manual, Automatic Transmission

It is much more difficult to diagnose a error that occurs intermittently rather than continuously. Most intermittent errors are caused by poor electric connections or improper wiring. In this case, careful checking of suspected circuits may help prevent the replacement of good parts. A visual check only may not find the cause of the errors. A road test with CONSULT-III (or GST) or a circuit tester connected should be performed. Follow the AT-43, "WORK FLOW" .
[Figure SAT632I. Text in the figure: CAUSE; INFO..]

# [AT-42] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › INTRODUCTION (continued) — 2007 350Z service manual, Automatic Transmission

Before undertaking actual checks, take a few minutes to talk with a customer who approaches with a driveability complaint. The customer can supply good information about such errors, especially intermittent ones. Find out what symptoms are present and under what conditions they occur. A “DIAGNOSTIC WORKSHEET” as shown on the example (Refer to AT-44 ) should be used. Start your diagnosis by looking for “conventional” errors first. This will help troubleshoot driveability errors on an electronically controlled engine vehicle. Also check related Service bulletins.
[Figure SEF234G.]

# [AT-43] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › WORK FLOW — 2007 350Z service manual, Automatic Transmission

A good understanding of the malfunction conditions can make troubleshooting faster and more accurate. In general, each customer feels differently about a malfunction. It is important to fully understand the symptoms or conditions for a customer complaint. Make good use of the two sheets provided, AT-44, "Information from Customer"  and AT-44, "Diagnostic Worksheet Chart" , to perform the best troubleshooting possible.

# [AT-43] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › WORK FLOW › Work Flow Chart — 2007 350Z service manual, Automatic Transmission

[Figure SCIA7037E. Text in the figure: Check in; Listen to customer complaints and fill out “Information; Refer to “Fail-safe” *3.; From Customer" *1.; Check, PRINT OUT or write down (1st trip) DTC and freeze; frame data. (Pre-check) Then erase.; Paste it in repair order sheet.; Also check related service bulletins.; Check A/T fluid level and condition. If NG, place check on; Refer to “A/T FLUID CHECK” *4.; the “DIAGNOSTIC WORKSHEET” *2; Perform “STALL TEST” and “LINE PRESSURE TEST”.; Refer to “STALL TEST” and “LINE PRESSURE TEST” *5.; Perform “DTC Confirmation Procedure” if the (1st trip) DTC; Follow “ROAD TEST” procedure. *6.; is savailable.; Perform “ROAD TEST” and place checks for NG Items on; the “DIAGNOSTIC WORKSHEET”.; No NG item or NG items; NG items including; not including any OBD-II; OBD-II (1st trip); DTC or TCM self-diagnostic; DTC or TCM; items; self-diagnostic item;

# [AT-43] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › WORK FLOW › Work Flow Chart (continued) — 2007 350Z service manual, Automatic Transmission

• For OBD-II DTC or TCM self-diagnosis NG items:; • Refer to “CONSULT-II Function(A/T)” *7.; —Inspect each component.; • Perform “ROAD TEST” for all items.; • Perform “DTC Confirmation Procedure” or “ROAD TEST”; -Repair/Replace.; • Proceed if self-diagnosis detects no malfunction.; (Non-self-diagnostic items, especially those that require; and place checks for NG items on the “DIAGNOSTIC; A/T removal, should be repaired in the following steps.); WORKSHEET”again.; Refer to EC-(*17), “Emission-related Diagnostic; Perform “DTC Confirmation Procedure” for following; Information”.; OBD-II items and place checks for NG items on the; “DIAGNOSTIC WORKSHEET”.; Refer to; • For all remaining malfunctions:; • ON BOARD DIAGNOSTIC(OBD) SYSTEM *8.;

# [AT-43] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › WORK FLOW › Work Flow Chart (continued) — 2007 350Z service manual, Automatic Transmission

[Figure SCIA7037E, text continued: -Repair/Replacec.; TROUBLE DIAGNOSIS *9.; Trouble diagnosis for DTC *10 - *11.; Perform “ROAD TEST” and confirm all malfunctions are; TROUBLE DIAGNOSIS FOR SYMPTOMS *12.; elimainated.; Symptom Chart *13.; Erase DTC form TCM and ECM memories.; Refer to “HOW TO ERASE DTC” *14.; NG; Final check; Refer to “DTC Confirmation Procedure” *15 - *16.; Confirm that the incident is completely fixed by performing; “DTC Confirmation Procedure”.; Then, erase the unnecessary (already fixed) 1st trip DTCs; OK; in ECM and TCM.; Check out.]
    *1. AT-44    *2. AT-44    *3. AT-40
    *4. AT-49    *5. AT-49, AT-50    *6. AT-52
    *7. AT-84    *8. AT-37    *9. AT-40
    *10. AT-94    *11. AT-157    *12. AT-169
    *13. AT-59    *14. AT-38    *15. AT-94
    *16. AT-157    *17. EC-48

# [AT-44] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Information from Customer — 2007 350Z service manual, Automatic Transmission

KEY POINTS
• WHAT..... Vehicle & A/T model
• WHEN..... Date, Frequencies
• WHERE..... Road conditions
• HOW..... Operating conditions, Symptoms

| Customer name MR/MS | Model & Year | VIN |
|---|---|---|
| Trans. Model | Engine | Mileage |
| Incident Date | Manuf. Date | In Service Date |
| Frequency | • Continuous • Intermittent ( times a day) | • Continuous • Intermittent ( times a day) |
| Symptoms | • Vehicle does not move. (• Any position • Particular position) |  |
| Symptoms | • No up-shift (• 1st → 2nd • 2nd → 3rd • 3rd → 4th • 4th → 5th) |  |
| Symptoms | • No down-shift (• 5th → 4th • 4th → 3rd • 3rd → 2nd • 2nd → 1st) |  |
| Symptoms | • Lock-up malfunction | • Lock-up malfunction |
| Symptoms | • Shift point too high or too low. | • Shift point too high or too low. |

# [AT-44] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Information from Customer (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Customer name MR/MS | Model & Year | VIN |
|---|---|---|
| Symptoms | • Shift shock or slip (• N → D • Lock-up • Any drive position) |  |
| Symptoms | • Noise or vibration | • Noise or vibration |
| Symptoms | • No kick down | • No kick down |
| Symptoms | • No pattern select | • No pattern select |
| Symptoms | • Others ( ) | • Others ( ) |
| A/T CHECK indicator lamp | • Continuously lit | • Not lit |
| Malfunction indicator lamp (MIL) | • Continuously lit | • Not lit |

# [AT-44] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart — 2007 350Z service manual, Automatic Transmission

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1 | • Read the item on cautions concerning fail-safe and understand the customer's complaint. |  |  |  | AT-40 |
| 2 | • A/T fluid inspection |  |  |  | AT-49 |
| 2 |  | • Leak (Repair leak location.) • State • Amount | • Leak (Repair leak location.) • State • Amount | • Leak (Repair leak location.) • State • Amount | AT-49 |
| 3 | • Stall test and line pressure test |  |  |  | AT-49, AT-50 |
| 3 |  | • Stall test | • Stall test | • Stall test | AT-49, AT-50 |
| 3 |  |  | • Torque converter one-way clutch • Front brake • High and low reverse clutch • Low coast brake • Forward brake • Reverse brake • Forward one-way clutch | • 1st one-way clutch • 3rd one-way clutch • Engine • Line pressure low • Except for input clutch and direct clutch, clutches and brakes OK | AT-49, AT-50 |

# [AT-44] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 3 |  | • Line pressure inspection - Suspected part: | • Line pressure inspection - Suspected part: | • Line pressure inspection - Suspected part: | AT-49, AT-50 |

# [AT-45] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | • Perform all road tests and enter checks in required inspection items. |  |  | AT-52 |
| 4 | 4-1. | Check before engine is started |  | AT-53 |
| 4 | 4-1. | • AT-172, "A/T Check Indicator Lamp Does Not Come On" • Perform self-diagnostics. Enter checks for detected items. AT-86 , AT-92 |  | AT-53 |

# [AT-45] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-1. |  | • AT-94, "DTC U1000 CAN COMMUNICATION LINE" • AT-97, "DTC P0615 START SIGNAL CIRCUIT" • AT-101, "DTC P0700 TCM" • AT-102, "DTC P0705 PARK/NEUTRAL POSITION SWITCH" • AT-106, "DTC P0717 TURBINE REVOLUTION SENSOR" • AT-108, "DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR)" • AT-113, "DTC P0725 ENGINE SPEED SIGNAL" • AT-115, "DTC P0731 A/T 1ST GEAR FUNCTION" • AT-117, "DTC P0732 A/T 2ND GEAR FUNCTION" • AT-119, "DTC P0733 A/T 3RD GEAR FUNCTION" • AT-121, "DTC P0734 A/T 4TH GEAR FUNCTION" • AT-123, "DTC P0735 A/T 5TH GEAR FUNCTION" • AT-125, "DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID |  |

# [AT-45] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-1. |  | VALVE" • AT-127, "DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP)" • AT-129, "DTC P0745 LINE PRESSURE SOLENOID VALVE" • AT-131, "DTC P1705 THROTTLE POSITION SENSOR" • AT-134, "DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT" • AT-139, "DTC P1721 VEHICLE SPEED SENSOR MTR" • AT-141, "DTC P1730 A/T INTERLOCK" • AT-143, "DTC P1731 A/T 1ST ENGINE BRAKING" • AT-145, "DTC P1752 INPUT CLUTCH SOLENOID VALVE" • AT-147, "DTC P1757 FRONT BRAKE SOLENOID VALVE" • AT-149, "DTC P1762 DIRECT CLUTCH SOLENOID VALVE" • AT-151, "DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE" • AT-153, "DTC P1772 LOW COAST BRAKE SOLENOID VALVE" • AT-155, "DTC P1774 |  |

# [AT-45] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-1. |  | LOW COAST BRAKE SOLENOID VALVE FUNCTION" • AT-157, "DTC P1815 MANUAL MODE SWITCH" |  |
| 4 | 4-2. | Check at Idle |  | AT-53 |
| 4 | 4-2. | • AT-173, "Engine Cannot Be Started in “P” or “N” Position" • AT-173, "In “P” Position, Vehicle Moves When Pushed" • AT-174, "In “N” Position, Vehicle Moves" • AT-175, "Large Shock (“N” to “D” Position)" • AT-177, "Vehicle Does Not Creep Backward in “R” Position" • AT-179, "Vehicle Does Not Creep Forward in “D” Position" |  | AT-53 |
| 4 | 4-3. | Cruise test |  | AT-55 |
| 4 | 4-3. | Part 1 | Part 1 | AT-55 |

# [AT-45] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. | • AT-181, "Vehicle Cannot Be Started from D1" • AT-183, "A/T Does Not Shift: D1 → D2" • AT-185, "A/T Does Not Shift: D2 → D3" • AT-187, "A/T Does Not Shift: D3 → D4" • AT-189, "A/T Does Not Shift: D4 → D5" • AT-191, "A/T Does Not Lock-up" • AT-193, "A/T Does Not Hold Lock-up Condition" • AT-194, "Lock-up Is Not Released" • AT-195, "Engine Speed Does Not Return to Idle" |  | AT-55 |

# [AT-46] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. | Part 2 |  | AT-57 |
| 4 | 4-3. | • AT-181, "Vehicle Cannot Be Started from D1" • AT-183, "A/T Does Not Shift: D1 → D2" • AT-185, "A/T Does Not Shift: D2 → D3" • AT-187, "A/T Does Not Shift: D3 → D4" |  | AT-57 |
| 4 | 4-3. | Part 3 | Part 3 | AT-58 |

# [AT-46] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. | • AT-196, "Cannot Be Changed to Manual Mode" • AT-196, "A/T Does Not Shift: 5th Gear → 4th Gear" • AT-198, "A/T Does Not Shift: 4th Gear → 3rd Gear" • AT-199, "A/T Does Not Shift: 3rd Gear → 2nd Gear" • AT-201, "A/T Does Not Shift: 2nd Gear → 1st Gear" • AT-202, "Vehicle Does Not Decelerate by Engine Brake" • Perform self-diagnostics. Enter checks for detected items. AT-86 , AT-92 |  | AT-58 |

# [AT-46] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. |  | • AT-94, "DTC U1000 CAN COMMUNICATION LINE" • AT-97, "DTC P0615 START SIGNAL CIRCUIT" • AT-101, "DTC P0700 TCM" • AT-102, "DTC P0705 PARK/NEUTRAL POSITION SWITCH" • AT-106, "DTC P0717 TURBINE REVOLUTION SENSOR" • AT-108, "DTC P0720 VEHICLE SPEED SENSOR A/T (REVOLUTION SENSOR)" • AT-113, "DTC P0725 ENGINE SPEED SIGNAL" • AT-115, "DTC P0731 A/T 1ST GEAR FUNCTION" • AT-117, "DTC P0732 A/T 2ND GEAR FUNCTION" • AT-119, "DTC P0733 A/T 3RD GEAR FUNCTION" • AT-121, "DTC P0734 A/T 4TH GEAR FUNCTION" • AT-123, "DTC P0735 A/T 5TH GEAR FUNCTION" • AT-125, "DTC P0740 TORQUE CONVERTER CLUTCH SOLENOID |  |

# [AT-46] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. |  | VALVE" • AT-127, "DTC P0744 A/T TCC S/V FUNCTION (LOCK-UP)" • AT-129, "DTC P0745 LINE PRESSURE SOLENOID VALVE" • AT-131, "DTC P1705 THROTTLE POSITION SENSOR" • AT-134, "DTC P1710 A/T FLUID TEMPERATURE SENSOR CIRCUIT" • AT-139, "DTC P1721 VEHICLE SPEED SENSOR MTR" • AT-141, "DTC P1730 A/T INTERLOCK" • AT-143, "DTC P1731 A/T 1ST ENGINE BRAKING" • AT-145, "DTC P1752 INPUT CLUTCH SOLENOID VALVE" • AT-147, "DTC P1757 FRONT BRAKE SOLENOID VALVE" • AT-149, "DTC P1762 DIRECT CLUTCH SOLENOID VALVE" • AT-151, "DTC P1767 HIGH AND LOW REVERSE CLUTCH SOLENOID VALVE" • AT-153, "DTC P1772 LOW COAST BRAKE SOLENOID VALVE" • AT-155, "DTC P1774 |  |

# [AT-46] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis for Quick and Accurate Repair › DIAGNOSTIC WORKSHEET › Diagnostic Worksheet Chart (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

|  |  |  |  |  |
|---|---|---|---|---|
| 4 | 4-3. |  | LOW COAST BRAKE SOLENOID VALVE FUNCTION" • AT-157, "DTC P1815 MANUAL MODE SWITCH" |  |
| 5 | • Inspect each system for items found to be NG in the self-diagnostics and repair or replace the malfunctioning parts. |  |  |  |
| 6 | • Perform all road tests and enter the checks again for the required items. |  |  | AT-52 |
| 7 | • For any remaining NG items, perform the “diagnostics procedure” and repair or replace the malfunctioning parts. See the chart for diagnostics by symptoms. (This chart also contains other symptoms and inspection procedures.) |  |  | AT-59 |
| 8 | • Erase the results of the self-diagnostics from TCM and ECM. |  |  | AT-93, AT-38 |
