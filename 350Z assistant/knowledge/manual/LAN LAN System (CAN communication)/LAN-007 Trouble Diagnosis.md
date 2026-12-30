# [LAN-7 to LAN-15] TROUBLE DIAGNOSIS — 2007 350Z service manual, LAN System (CAN communication) — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LAN (LAN System (CAN communication)), LAN-7 to LAN-15 (LAN.pdf pages 7–15), parts group 00004, Revision: 2006 November.

In this file: Condition of Error Detection (LAN-7); Symptom When Error Occurs in CAN Communication System (LAN-8); Self-Diagnosis (LAN-12); CAN Diagnostic Support Monitor (LAN-13).

# [LAN-7] TROUBLE DIAGNOSIS › Condition of Error Detection — 2007 350Z service manual, LAN System (CAN communication)

“U1000” or “U1001” is indicated on SELF-DIAG RESULTS on CONSULT-III if CAN communication signal is not transmitted or received between units for 2 seconds or more.
**CAN COMMUNICATION SYSTEM ERROR**
• CAN communication line open (CAN-H, CAN-L, or both)
• CAN communication line short (ground, between CAN communication lines, other harnesses)
• Error of CAN communication control circuit of the unit connected to CAN communication line

# [LAN-7] TROUBLE DIAGNOSIS › Condition of Error Detection › WHEN INDICATED “U1000” OR “U1001” IS INDICATED EVEN THOUGH CAN COMMUNICATION SYSTEM IS NORMAL — 2007 350Z service manual, LAN System (CAN communication)

• Removal/installation of parts: Error may be detected when removing and installing CAN communication unit and related parts while turning the ignition switch ON. (A DTC except for CAN communication may be detected.)
• Fuse blown out (removed): CAN communication of the unit may cease.
• Voltage drop: Error may be detected if voltage drops due to discharged battery when turning the ignition switch ON (Depending on the control unit which carries out CAN communication).
• Error may be detected if the power supply circuit of the control unit, which carries out CAN communication, malfunctions (Depending on the control unit which carries out CAN communication).
• Error may be detected if reprogramming is not completed normally.
**NOTE:**
CAN communication system is normal if “U1000” or “U1001” is indicated on SELF-DIAG RESULTS of CON- SULT-III under the above conditions. Erase the memory of the self-diagnosis of each unit.

# [LAN-8] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System — 2007 350Z service manual, LAN System (CAN communication)

In CAN communication system, multiple units mutually transmit and receive signals. Each unit cannot transmit and receive signals if any error occurs on CAN communication line. Under this condition, multiple control units related to the root cause malfunction or go into fail-safe mode.
**ERROR EXAMPLE**
**NOTE:**
• Each vehicle differs in symptom of each unit under fail-safe mode and CAN communication line wiring.
• Refer to LAN-41, "Abbreviation List"  for the unit abbreviation.

# [LAN-8] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: TCM branch line open circuit — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8738E. Text in the figure: Open; ECM; BCM; DLC; EPS; M&A; ABS; TCM; IPDM-E.]

| Unit name | Symptom |
|---|---|
| ECM | Engine torque limiting is affected, and shift harshness increases. |
| BCM | Reverse warning chime does not sound. |
| EPS control unit | Normal operation. |
| Combination meter | • Shift position indicator and OD OFF indicator turn OFF. • Warning lamps turn ON. |
| ABS actuator and electric unit (control unit) | Normal operation. |
| TCM | No impact on operation. |
| IPDM E/R | Normal operation. |

# [LAN-9] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: Data link connector branch line open circuit — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8739E. Text in the figure: Open; ECM; BCM; DLC; EPS; M&A; ABS; TCM; IPDM-E.]

| Unit name | Symptom |
|---|---|
| ECM | Normal operation. |
| BCM | Normal operation. |
| EPS control unit | Normal operation. |
| Combination meter | Normal operation. |
| ABS actuator and electric unit (control unit) | Normal operation. |
| TCM | Normal operation. |
| IPDM E/R | Normal operation. |

**NOTE:**
• When data link connector branch line is open, transmission and reception of CAN communication signals is not affected. Therefore, no symptoms occur. However, be sure to repair malfunctioning circuit.
• When data link connector branch line is open, “ECU list” displayed on the CONSULT-III “CAN DIAG SUP- PORT MNTR” may be the same as when the CAN communication line has short-circuit. However, symptoms differ depending on the case. See below chart for the differences.

# [LAN-9] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: Data link connector branch line open circuit (continued) — 2007 350Z service manual, LAN System (CAN communication)

|  | “ECU list” on the “CAN DIAG SUPPORT MNTR” (CONSULT-III) | Difference of symptom |
|---|---|---|
| Data link connector branch line open circuit | All Diag on CAN units are not indicated. | Normal operation. |
| CAN-H, CAN-L harness short-circuit | All Diag on CAN units are not indicated. | Most the units which are connected to the CAN communication system enter fail-safe mode or are deactivated. |

# [LAN-10] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: Main Line Between Data Link Connector and ABS Actuator and Electric Unit (Control Unit) Open Circuit — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8740E. Text in the figure: Open; ECM; BCM; DLC; EPS; M&A; ABS; TCM; IPDM-E.]

| Unit name | Symptom |
|---|---|
| ECM | Engine torque limiting is affected, and shift harshness increases. |
| BCM | • Reverse warning chime does not sound. • The front wiper moves under continuous operation mode even though the front wiper switch being in the intermittent position. |
| EPS control unit | The steering effort increases. |
| Combination meter | • The shift position indicator and OD OFF indicator turn OFF. • The speedometer is inoperative. • The odo/trip meter stops. |
| ABS actuator and electric unit (control unit) | Normal operation. |
| TCM | No impact on operation. |
| IPDM E/R | When the ignition switch is ON, • The headlamps (Lo) turn ON. • The cooling fan continues to rotate. |

# [LAN-11] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: CAN-H, CAN-L Harness Short Circuit — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8741E. Text in the figure: Short; ECM; BCM; DLC; EPS; M&A; ABS; TCM; IPDM-E.]

| Unit name | Symptom |
|---|---|
| ECM | • Engine torque limiting is affected, and shift harshness increases. • Engine speed drops. |
| BCM | • Reverse warning chime does not sound. • The front wiper moves under continuous operation mode even though the front wiper switch being in the intermittent position. • The room lamp does not turn ON. • The engine does not start (if an error or malfunction occurs while turning the ignition switch is OFF.) • The steering lock does not release (if an error or malfunction occurs while turning the ignition switch is OFF.) |
| EPS control unit | The steering effort increases. |
| Combination meter | • The tachometer and the speedometer do not move. • Warning lamps turn ON. • Indicator lamps do not turn ON. |
| ABS actuator and electric unit (control unit) | Normal operation. |
| TCM | No impact on operation. |

# [LAN-11] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Symptom When Error Occurs in CAN Communication System › ERROR EXAMPLE › Example: CAN-H, CAN-L Harness Short Circuit (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Unit name | Symptom |
|---|---|
| IPDM E/R | When the ignition switch is ON, • The headlamps (Lo) turn ON. • The cooling fan continues to rotate. |

# [LAN-12] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Self-Diagnosis — 2007 350Z service manual, LAN System (CAN communication)

| DTC | Self-diagnosis item (CONSULT-III indication) | DTC detection condition | Inspection/Action |
|---|---|---|---|
| U1000 | CAN COMM CIRCUIT | When ECM is not transmitting or receiving CAN communication signal of OBD (emission-related diagnosis) for 2 seconds or more. | Refer to LAN-15, "TROUBLE DIAG- NOSES WORK FLOW" . |
| U1000 | CAN COMM CIRCUIT | When a control unit (except for ECM) is not transmitting or receiving CAN communication signal for 2 seconds or more. | Refer to LAN-15, "TROUBLE DIAG- NOSES WORK FLOW" . |
| U1001 | CAN COMM CIRCUIT | When ECM is not transmitting or receiving CAN communication signal other than OBD (emission-related diagnosis) for 2 seconds or more. | Refer to LAN-15, "TROUBLE DIAG- NOSES WORK FLOW" . |

# [LAN-12] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › Self-Diagnosis (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| DTC | Self-diagnosis item (CONSULT-III indication) | DTC detection condition | Inspection/Action |
|---|---|---|---|
| U1002 | SYSTEM COMM | When a control unit is not transmitting or receiving CAN communication signal for 2 seconds or less. | Start the inspection. Refer to the applicable section of the indicated control unit. |
| U1010 | CONTROL UNIT [CAN] | When an error is detected during the initial diagnosis for CAN controller of each control unit. | Replace the control unit indicating “U1010”. |

# [LAN-13] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor — 2007 350Z service manual, LAN System (CAN communication)

CONSULT-III and CAN diagnostic support monitor (on-board diagnosis function) are used for detecting root cause.
**MONITOR ITEM (CONSULT-III)**
          **Example: CAN DIAG SUPPORT MNTR indication**
[Figure PKID1075E. Text in the figure: Without PAST; With PAST; ECM; PRSNT | PAST; PRSNT PAST; INITIAL DIAG; OK; TRANSMIT DIAG; VDC/TCS/ABS; TCM; METER/M&A; UNKWN; BCM/SEC; ICC; HVAC; IPDM E/R; EPS; e4WD; AWD/4WD.]

# [LAN-13] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor › MONITOR ITEM (CONSULT-III) › Without PAST — 2007 350Z service manual, LAN System (CAN communication)

| Item | PRSNT | Description |
|---|---|---|
| Initial diagnosis | OK | Normal at present |
| Initial diagnosis | NG | Control unit error (Except for some control units) |
| Transmission diagnosis | OK | Normal at present |
| Transmission diagnosis | UNKWN | Unable to transmit signals for 2 seconds or more. |
| Transmission diagnosis | UNKWN | Diagnosis not performed |
| Control unit name (Reception diagnosis) | OK | Normal at present |
| Control unit name (Reception diagnosis) | UNKWN | Unable to receive signals for 2 seconds or more. |
| Control unit name (Reception diagnosis) | UNKWN | Diagnosis not performed |
| Control unit name (Reception diagnosis) | UNKWN | No control unit for receiving signals. (No applicable optional parts) |

# [LAN-13] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor › MONITOR ITEM (CONSULT-III) › With PAST — 2007 350Z service manual, LAN System (CAN communication)

| Item | PRSNT | PAST | Description |
|---|---|---|---|
| Transmission diagnosis | OK | OK | Normal at present and in the past |
| Transmission diagnosis | OK | 1 – 39 | Normal at present, but unable to transmit signals for 2 seconds or more in the past. (The number indicates the number of ignition switch cycles from OFF to ON.) |
| Transmission diagnosis | UNKWN | 0 | Unable to transmit signals for 2 seconds or more at present. |
| Control unit name (Reception diagnosis) | OK | OK | Normal at present and in the past |
| Control unit name (Reception diagnosis) | OK | 1 – 39 | Normal at present, but unable to receive signals for 2 seconds or more in the past. (The number indicates the number of ignition switch cycles from OFF to ON.) |
| Control unit name (Reception diagnosis) | UNKWN | 0 | Unable to receive signals for 2 seconds or more at present |
| Control unit name (Reception diagnosis) | – | – | Diagnosis not performed. |

# [LAN-13] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor › MONITOR ITEM (CONSULT-III) › With PAST (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Item | PRSNT | PAST | Description |
|---|---|---|---|
| Control unit name (Reception diagnosis) | – | – | No control unit for receiving signals. (No applicable optional parts) |

# [LAN-14] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor › MONITOR ITEM (ON-BOARD DIAGNOSIS) — 2007 350Z service manual, LAN System (CAN communication)

**NOTE:**
For some models, CAN communication diagnosis result is received from the vehicle monitor. (CONSULT-III is not available.)
**Example: Vehicle Display**

| Item | Result indicated | Error counter | Description |
|---|---|---|---|
| CAN_COMM (Initial diagnosis) | OK | 0 | Normal at present |
| CAN_COMM (Initial diagnosis) | NG | 1 – 50 | Control unit error (The number indicates how many times diagnosis has been run.) |
| CAN_CIRC_1 (Transmission diagnosis) | OK | 0 | Normal at present |
| CAN_CIRC_1 (Transmission diagnosis) | UNKWN | 1 – 50 | Unable to transmit for 2 seconds or more at present. (The number indicates how many times diagnosis has been run.) |
| CAN_CIRC_2 – 9 (Reception diagnosis of each unit) | OK | 0 | Normal at present |

# [LAN-14] TROUBLE DIAGNOSIS [CAN FUNDAMENTAL] › CAN Diagnostic Support Monitor › MONITOR ITEM (ON-BOARD DIAGNOSIS) (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Item | Result indicated | Error counter | Description |
|---|---|---|---|
| CAN_CIRC_2 – 9 (Reception diagnosis of each unit) | UNKWN | 1 – 50 | Unable to transmit for 2 seconds or more at present. (The number indicates how many times diagnosis has been run.) |
| CAN_CIRC_2 – 9 (Reception diagnosis of each unit) | UNKWN | 1 – 50 | Diagnosis not performed. |
| CAN_CIRC_2 – 9 (Reception diagnosis of each unit) | UNKWN | 1 – 50 | No control unit for receiving signals. (No applicable optional parts) |
