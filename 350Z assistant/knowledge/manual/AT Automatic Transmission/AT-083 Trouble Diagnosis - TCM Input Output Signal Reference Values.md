# [AT-83 to AT-91] TROUBLE DIAGNOSIS — TCM Input/Output Signal Reference Values — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-83 to AT-91 (AT.pdf pages 83–91), parts group 00004, Revision: 2006 November. Part 8 of 9 of the topic “TROUBLE DIAGNOSIS”.

In this file: TCM Input/Output Signal Reference Values (AT-83); CONSULT-III Function (TRANSMISSION) (AT-84).

# [AT-83] TROUBLE DIAGNOSIS › TCM Input/Output Signal Reference Values › A/T ASSEMBLY HARNESS CONNECTOR TERMINAL LAYOUT — 2007 350Z service manual, Automatic Transmission

[Figure SCIA1658E.]
**TCM INSPECTION TABLE**
Data are reference value and are measured between each terminal and ground.

| Terminal | Wire color | Item | Condition |  | Data (Approx.) |
|---|---|---|---|---|---|
| 1 | G | Power supply (Memory back-up) | Always |  | Battery voltage |
| 2 | G | Power supply (Memory back-up) | Always |  | Battery voltage |
| 3 | L | CAN-H | — |  | — |
| 4 | PU/W | K-line (CONSULT- III signal) | The terminal is connected to the data link connector for CONSULT-III. |  | — |
| 5 | B | Ground | Always |  | 0 V |
| 6 | Y/R | Power supply |  | — | Battery voltage |
| 6 | Y/R | Power supply |  | — | 0 V |
| 7 | Y | Back-up lamp relay |  | Selector lever in “R” position. | 0 V |
| 7 | Y | Back-up lamp relay |  | Selector lever in other positions. | Battery voltage |

# [AT-83] TROUBLE DIAGNOSIS › TCM Input/Output Signal Reference Values › TCM INSPECTION TABLE (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Terminal | Wire color | Item | Condition |  | Data (Approx.) |
|---|---|---|---|---|---|
| 8 | P | CAN-L | — |  | — |
| 9 | GY/R | Starter relay |  | Selector lever in “N” and “P” positions. | Battery voltage |
| 9 | GY/R | Starter relay |  | Selector lever in other positions. | 0 V |
| 10 | B | Ground | Always |  | 0 V |

# [AT-84] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) — 2007 350Z service manual, Automatic Transmission

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.
**FUNCTION**

| Diagnostic test mode | Function |
|---|---|
| Work support | This mode enables a technician to adjust some devices faster and more accurately by following the indications on CONSULT-III. |
| Self-diagnostic results | Self-diagnostic results can be read and erased quickly. |
| Data monitor | Input/Output data in the ECU can be read. |
| CAN diagnostic support monitor | The results of transmit/receive diagnosis of CAN communication can be read. |
| Function test | Performed by CONSULT-III instead of a technician to determine whether each system is “OK” or “NG”. |
| DTC work support | Select the operating condition to confirm Diagnosis Trouble Codes. |
| ECU part number | TCM part number can be read. |

# [AT-84] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE — 2007 350Z service manual, Automatic Transmission

**NOTICE:**
1. The CONSULT-III electrically displays shift timing and lock-up timing (that is, operation timing of each solenoid). Check for time difference between actual shift timing and the CONSULT-III display. If the difference is noticeable, mechanical parts (except solenoids, sensors, etc.) may be malfunctioning. Check mechanical parts using applicable diagnostic procedures.
2. Shift schedule (which implies gear position) displayed on CONSULT-III and that indicated in Service Manual may differ slightly. This occurs because of the following reasons:
– Actual shift schedule has more or less tolerance or allowance,
– Shift schedule indicated in Service Manual refers to the point where shifts start, and
– Gear position displayed on CONSULT-III indicates the point where shifts are completed.
3. Display of solenoid valves on CONSULT-III changes at the start of shifting, while gear position is displayed upon completion of shifting (which is computed by TCM).

# [AT-84] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE (continued) — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| ATF TEMP SE 1 | 0°C (32° F) – 20°C (68°F) – 80°C (176°F) | 3.3 – 2.7 – 0.9 V |
| ATF TEMP SE 2 | 0°C (32° F) – 20°C (68°F) – 80°C (176°F) | 3.3 – 2.5 – 0.7 V |
| ATF TEMP 1 | Ignition switch ON | Measured ATF temperature is displayed. |
| TCC SOLENOID | Lock-up is active | 0.4 – 0.6 A |
| SLCT LVR POSI | Selector lever in “N” and “P” positions. | N/P |
| SLCT LVR POSI | Selector lever in “R” position. | R |
| SLCT LVR POSI | Selector lever in “D” position. | D |
| VHCL/S SE-A/T | During driving | Approximately matches the speedometer reading. |
| VEHICLE SPEED | During driving | Approximately matches the speedometer reading. |

# [AT-84] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| ENGINE SPEED | Engine running | Closely matches the tachometer reading. |
| LINE PRES SOL | During driving | 0.2 – 0.6 A |
| TURBINE REV | During driving (lock-up ON) | Approximately matches the engine speed. |
| VHCL/S SE-MTR | During driving | Approximately matches the speedometer reading. |
| ATF PRES SW 2 | Low coast brake engaged. Refer to AT-19 . | ON |

          Low coast brake disengaged. Refer to AT-19 .    OFF

# [AT-85] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE (continued) — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| I/C SOLENOID | Input clutch disengaged. Refer to AT-19 . | 0.6 – 0.8 A |
| I/C SOLENOID | Input clutch engaged. Refer to AT-19 . | 0 – 0.05 A |
| FR/B SOLENOID | Front brake engaged. Refer to AT-19 . | 0.6 – 0.8 A |
| FR/B SOLENOID | Front brake disengaged. Refer to AT-19 . | 0 – 0.05 A |
| D/C SOLENOID | Direct clutch disengaged. Refer to AT-19 . | 0.6 – 0.8 A |
| D/C SOLENOID | Direct clutch engaged. Refer to AT-19 . | 0 – 0.05 A |
| HLR/C SOL | High and low reverse clutch disengaged. Refer to AT-19 . | 0.6 – 0.8 A |
| HLR/C SOL | High and low reverse clutch engaged. Refer to AT-19 . | 0 – 0.05 A |
| ON OFF SOL | Low coast brake engaged. Refer to AT-19 . | ON |

# [AT-85] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| ON OFF SOL | Low coast brake disengaged. Refer to AT-19 . | OFF |
| MANU MODE SW | Manual shift gate position (neutral) | ON |
| MANU MODE SW | Other than the above | OFF |
| NON M-MODE SW | Manual shift gate position | OFF |
| NON M-MODE SW | Other than the above | ON |
| UP SW LEVER | Selector lever: + side | ON |
| UP SW LEVER | Other than the above | OFF |
| DOWN SW LEVER | Selector lever: - side | ON |
| DOWN SW LEVER | Other than the above | OFF |
| STARTER RELAY | Selector lever in “N” and “P” positions. | ON |
| STARTER RELAY | Selector lever in other positions. | OFF |
| ACCELE POSI | Released accelerator pedal. | 0.0/8 |
| ACCELE POSI | Fully depressed accelerator pedal. | 8.0/8 |
| CLSD THL POS | Released accelerator pedal. | ON |
| CLSD THL POS | Fully depressed accelerator pedal. | OFF |
| W/O THL POS | Fully depressed accelerator pedal. | ON |

# [AT-85] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › CONSULT-III REFERENCE VALUE (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Item name | Condition | Display value (Approx.) |
|---|---|---|
| W/O THL POS | Released accelerator pedal. | OFF |
| BRAKE SW | Depressed brake pedal. | ON |
| BRAKE SW | Released brake pedal. | OFF |
| GEAR | During driving | 1, 2, 3, 4, 5 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE — 2007 350Z service manual, Automatic Transmission

After performing self-diagnosis, place check marks for results on the AT-44, "DIAGNOSTIC WORKSHEET" . Reference pages are provided following the items.
**Display Items List**
          X: Applicable, —: Not applicable

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| Items (CONSULT-III screen terms) | Malfunction is detected when... | “TRANS- MISSION” with CON- SULT-III | MIL*¹ , “ENGINE” with CONSULT-III or GST | Reference page |
| CAN COMM CIRCUIT | When TCM is not transmitting or receiving CAN communication signal for 2 seconds or more. | U1000 | U1000 | AT-94 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| STARTER RELAY/ CIRC | If this signal is ON other than in “P” or “N” position, this is judged to be a malfunction. (And if it is OFF in “P” or “N” position, this too is judged to be a malfunction.) | P0615 | — | AT-97 |
| TCM | TCM is malfunctioning | P0700 | P0700 | AT-101 |
| PNP SW/CIRC | • PNP switch 1–4 signals input with impossible pattern. • “P” position is detected from “N” position without any other position being detected in between. | P0705 | P0705 | AT-102 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| TURBINE REV S/CIRC | • TCM does not receive the proper voltage signal from the sensor. • TCM detects an irregularity only at position of 4th gear for turbine revolution sensor 2. | P0717 | P0717 | AT-106 |
| VEH SPD SEN/CIR AT | • Signal from vehicle speed sensor A/T (Revolution sensor) not input due to cut line or the like. • Unexpected signal input during running. • After ignition switch is turned ON, unexpected signal input from vehicle speed sensor MTR before the vehicle starts moving. | P0720 | P0720 | AT-108 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| ENGINE SPEED SIG | TCM does not receive the CAN communication signal from the ECM. | P0725 | P0725 | AT-113 |
| A/T 1ST GR FNCTN | A/T cannot shift to 1st gear | P0731 | P0731 | AT-115 |
| A/T 2ND GR FNCTN | A/T cannot shift to 2nd gear | P0732 | P0732 | AT-117 |
| A/T 3RD GR FNCTN | A/T cannot shift to 3rd gear | P0733 | P0733 | AT-119 |
| A/T 4TH GR FNCTN | A/T cannot shift to 4th gear | P0734 | P0734 | AT-121 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| A/T 5TH GR FNCTN | A/T cannot shift to 5th gear | P0735 | P0735 | AT-123 |
| TCC SOLENOID/CIRC | Normal voltage not applied to solenoid due to cut line, short, or the like. | P0740 | P0740 | AT-125 |
| A/T TCC S/V FNCTN | • A/T cannot perform lock-up even if electrical circuit is good. • TCM detects as irregular by comparing difference value with slip rotation. | P0744 | P0744*² | AT-127 |

# [AT-86] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| L/PRESS SOL/CIRC | • Normal voltage not applied to solenoid due to cut line, short, or the like. • TCM detects as irregular by comparing target value with monitor value. | P0745 | P0745 | AT-129 |
| TP SEN/CIRC A/T | TCM does not receive the proper accelerator pedal position signals (input by CAN communication) from ECM. | P1705 | P1705 | AT-131 |
| ATF TEMP SEN/CIRC | During running, the A/T fluid temperature sensor signal voltage is excessively high or low. | P1710 | P0710 | AT-134 |

# [AT-87] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| Items (CONSULT-III screen terms) | Malfunction is detected when... | “TRANS- MISSION” with CON- SULT-III | MIL*¹ , “ENGINE” with CONSULT-III or GST | Reference page |
| VEH SPD SE/CIR-MTR | • Signal (CAN communication) from vehicle speed sensor MTR not input due to cut line or the like. • Unexpected signal input during running. | P1721 | — | AT-139 |
| A/T INTERLOCK | Except during shift change, the gear position and ATF pressure switch states are monitored and comparative judgment made. | P1730 | P1730 | AT-141 |

# [AT-87] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| A/T 1ST E/BRAKING | Each ATF pressure switch and solenoid current is monitored and if a pattern is detected having engine braking 1st gear other than in the M1 position, a malfunction is detected. | P1731 | — | AT-143 |
| I/C SOLENOID/CIRC | • Normal voltage not applied to solenoid due to functional malfunction, cut line, short, or the like. • TCM detects as irregular by comparing target value with monitor value. | P1752 | P1752 | AT-145 |
| FR/B SOLENOID/CIRC | • Normal voltage not applied to solenoid due to functional malfunction, cut line, short, or the like. • TCM detects as irregular by comparing target value with monitor value. | P1757 | P1757 | AT-147 |

# [AT-87] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| D/C SOLENOID/CIRC | • Normal voltage not applied to solenoid due to cut line, short, or the like. • TCM detects as irregular by comparing target value with monitor value. | P1762 | P1762 | AT-149 |
| HLR/C SOL/CIRC | • Normal voltage not applied to solenoid due to functional malfunction, cut line, short, or the like. • TCM detects as irregular by comparing target value with monitor value. | P1767 | P1767 | AT-151 |
| LC/B SOLENOID/CIRC | Normal voltage not applied to solenoid due to functional malfunction, cut line, short, or the like. | P1772 | P1772 | AT-153 |

# [AT-87] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › SELF-DIAGNOSTIC RESULT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Items (CONSULT-III screen terms) | Malfunction is detected when... | TCM self-diagnosis | OBD-II (DTC) | Reference page |
|---|---|---|---|---|
| LC/B SOLENOID FNCT | • TCM detects an improper voltage drop when it tries to operate the solenoid valve. • Condition of ATF pressure switch 2 is different from monitor value, and relation between gear position and actual gear ratio is irregular. | P1774 | P1774*² | AT-155 |
| MANU MODE SW/ CIRC | When an impossible pattern of switch signals is detected, a malfunction is detected. | P1815 | — | AT-157 |
| NO DTC IS DETECTED FURTHER TESTING MAY BE REQUIRED | No NG item has been detected. | X | X | — |

• *1
    : Refer to AT-39, "Malfunction Indicator Lamp (MIL)" .
• *2
    : These malfunctions cannot be displayed MIL if another malfunction is assigned to MIL.

# [AT-88] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List — 2007 350Z service manual, Automatic Transmission

X: Standard, —: Not applicable, ▼: Option

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| Monitored item (Unit) | ECU INPUT SIGNALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Remarks |
| VHCL/S SE-A/T (km/h) | X | X | ▼ | Revolution sensor |
| VHCL/S SE-MTR (km/h) | X | — | ▼ |  |
| ACCELE POSI (0.0/8) | X | — | ▼ | Accelerator pedal position signal |
| THROTTLE POSI (0.0/8) | X | X | ▼ | Degree of opening for accelerator recognized by the TCM. For fail-safe operation, the specific value used for control is displayed. |
| CLSD THL POS (ON/OFF) | X | — | ▼ | Signal input with CAN communications. |
| W/O THL POS (ON/OFF) | X | — | ▼ | Signal input with CAN communications. |
| BRAKE SW (ON/OFF) | X | — | ▼ | Stop lamp switch |

# [AT-88] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| GEAR | — | X | ▼ | Gear position recognized by the TCM updated after gear-shifting. |
| ENGINE SPEED (rpm) | X | X | ▼ |  |
| TURBINE REV (rpm) | X | X | ▼ |  |
| OUTPUT REV (rpm) | X | X | ▼ |  |
| GEAR RATIO | — | X | ▼ |  |
| TC SLIP SPEED (rpm) | — | X | ▼ | Difference between engine speed and torque converter input shaft speed. |
| F SUN GR REV (rpm) | — | — | ▼ |  |
| F CARR GR REV (rpm) | — | — | ▼ |  |
| ATF TEMP SE 1 (V) | X | — | ▼ |  |
| ATF TEMP SE 2 (V) | X | — | ▼ |  |
| ATF TEMP 1 (°C) | — | X | ▼ |  |
| ATF TEMP 2 (°C) | — | X | ▼ |  |
| BATTERY VOLT (V) | X | — | ▼ |  |

# [AT-88] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| ATF PRES SW 1 (ON/OFF) | X | X | ▼ | (for FR/B solenoid) |
| ATF PRES SW 2 (ON/OFF) | X | X | ▼ | (for LC/B solenoid) |
| ATF PRES SW 3 (ON/OFF) | X | X | ▼ | (for I/C solenoid) |
| ATF PRES SW 5 (ON/OFF) | X | X | ▼ | (for D/C solenoid) |
| ATF PRES SW 6 (ON/OFF) | X | X | ▼ | (for HLR/C solenoid) |
| PNP SW 1 (ON/OFF) | X | — | ▼ |  |
| PNP SW 2 (ON/OFF) | X | — | ▼ |  |
| PNP SW 3 (ON/OFF) | X | — | ▼ |  |
| PNP SW 4 (ON/OFF) | X | — | ▼ |  |
| 1 POSITION SW (ON/OFF) | X | — | ▼ |  |

# [AT-89] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| Monitored item (Unit) | ECU INPUT SIGNALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Remarks |
| SLCT LVR POSI | — | X | ▼ | Selector lever position is recognized by the TCM. For fail-safe operation, the specific value used for control is displayed. |
| OD CONT SW (ON/OFF) | X | — | ▼ | Not mounted but displayed. |
| POWERSHIFT SW (ON/OFF) | X | — | ▼ | Not mounted but displayed. |
| HOLD SW (ON/OFF) | X | — | ▼ | Not mounted but displayed. |
| MANU MODE SW (ON/OFF) | X | — | ▼ |  |
| NON M-MODE SW (ON/OFF) | X | — | ▼ |  |
| UP SW LEVER (ON/OFF) | X | — | ▼ |  |
| DOWN SW LEVER (ON/OFF) | X | — | ▼ |  |
| SFT UP ST SW (ON/OFF) | — | — | ▼ | Not mounted but displayed. |

# [AT-89] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| SFT DWN ST SW (ON/OFF) | — | — | ▼ | Not mounted but displayed. |
| ASCD-OD CUT (ON/OFF) | — | — | ▼ |  |
| ASCD-CRUISE (ON/OFF) | — | — | ▼ |  |
| ABS SIGNAL (ON/OFF) | — | — | ▼ |  |
| ACC OD CUT (ON/OFF) | — | — | ▼ | Not mounted but displayed |
| ACC SIGNAL (ON/OFF) | — | — | ▼ | Not mounted but displayed |
| TCS GR/P KEEP (ON/OFF) | — | — | ▼ |  |
| TCS SIGNAL 2 (ON/OFF) | — | — | ▼ |  |
| TCS SIGNAL 1 (ON/OFF) | — | — | ▼ |  |
| TCC SOLENOID (A) | — | X | ▼ |  |
| LINE PRES SOL (A) | — | X | ▼ |  |
| I/C SOLENOID (A) | — | X | ▼ |  |
| FR/B SOLENOID (A) | — | X | ▼ |  |

# [AT-89] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| D/C SOLENOID (A) | — | X | ▼ |  |
| HLR/C SOL (A) | — | X | ▼ |  |
| ON OFF SOL (ON/OFF) | — | — | ▼ | LC/B solenoid |
| TCC SOL MON (A) | — | — | ▼ |  |
| L/P SOL MON (A) | — | — | ▼ |  |
| I/C SL MON (A) | — | — | ▼ |  |
| FR/B SOL MON (A) | — | — | ▼ |  |
| D/C SOL MON (A) | — | — | ▼ |  |
| HLR/C SOL MON (A) | — | — | ▼ |  |
| ON OFF SOL MON (ON/OFF) | — | — | ▼ | LC/B solenoid |
| P POSI IND (ON/OFF) | — | — | ▼ |  |
| R POSI IND (ON/OFF) | — | — | ▼ |  |

# [AT-90] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| Monitored item (Unit) | ECU INPUT SIGNALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Remarks |
| N POSI IND (ON/OFF) | — | — | ▼ |  |
| D POSI IND (ON/OFF) | — | — | ▼ |  |
| 4TH POSI IND (ON/OFF) | — | — | ▼ |  |
| 3RD POSI IND (ON/OFF) | — | — | ▼ |  |
| 2ND POSI IND (ON/OFF) | — | — | ▼ |  |
| 1ST POSI IND (ON/OFF) | — | — | ▼ |  |
| MANU MODE IND (ON/OFF) | — | — | ▼ |  |
| POWER M LAMP (ON/OFF) | — | — | ▼ |  |
| F-SAFE IND/L (ON/OFF) | — | — | ▼ |  |
| ATF WARN LAMP (ON/OFF) | — | — | ▼ | Not mounted but displayed. |
| BACK-UP LAMP (ON/OFF) | — | — | ▼ |  |
| STARTER RELAY (ON/OFF) | — | — | ▼ |  |

# [AT-90] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| PNP SW3 MON (ON/OFF) | — | — | ▼ |  |
| C/V CLB ID1 | — | — | ▼ |  |
| C/V CLB ID2 | — | — | ▼ |  |
| C/V CLB ID3 | — | — | ▼ |  |
| UNIT CLB ID1 | — | — | ▼ |  |
| UNIT CLB ID2 | — | — | ▼ |  |
| UNIT CLB ID3 | — | — | ▼ |  |
| TRGT GR RATIO | — | — | ▼ |  |
| TRGT PRES TCC (kPa) | — | — | ▼ |  |
| TRGT PRES L/P (kPa) | — | — | ▼ |  |
| TRGT PRES I/C (kPa) | — | — | ▼ |  |
| TRGT PRE FR/B (kPa) | — | — | ▼ |  |
| TRGT PRES D/C (kPa) | — | — | ▼ |  |
| TRG PRE HLR/C (kPa) | — | — | ▼ |  |
| SHIFT PATTERN | — | — | ▼ |  |
| DRV CST JUDGE | — | — | ▼ |  |
| START RLY MON | — | — | ▼ |  |

# [AT-90] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| NEXT GR POSI | — | — | ▼ |  |
| SHIFT MODE | — | — | ▼ |  |
| MANU GR POSI | — | — | ▼ |  |
| VEHICLE SPEED (km/h) | — | X | ▼ | Vehicle speed recognized by the TCM. |
| Voltage (V) | — | — | ▼ | Displays the value measured by the voltage probe. |

# [AT-91] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DATA MONITOR MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

| Monitored item (Unit) | Monitor Item Selection |  |  | Remarks |
|---|---|---|---|---|
| Monitored item (Unit) | ECU INPUT SIGNALS | MAIN SIG- NALS | SELEC- TION FROM MENU | Remarks |
| Frequency (Hz) | — | — | ▼ | The value measured by the pulse probe is displayed. |
| DUTY-HI (high) (%) | — | — | ▼ | The value measured by the pulse probe is displayed. |
| DUTY-LOW (low) (%) | — | — | ▼ | The value measured by the pulse probe is displayed. |
| PLS WIDTH-HI (ms) | — | — | ▼ | The value measured by the pulse probe is displayed. |
| PLS WIDTH-LOW (ms) | — | — | ▼ | The value measured by the pulse probe is displayed. |

# [AT-91] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DTC WORK SUPPORT MODE › Display Items List — 2007 350Z service manual, Automatic Transmission

| DTC work support item | Description | Check item |
|---|---|---|
| 1ST GR FUNCTN P0731 | Following items for “1st gear function” can be confirmed. • Self-diagnosis status (whether the diagnosis is being performed or not) • Self-diagnostic results (OK or NG) | • Input clutch solenoid valve • Front brake solenoid valve • Direct clutch solenoid valve • High and low reverse clutch solenoid valve • Each clutch • Hydraulic control circuit |
| 2ND GR FUNCTN P0732 | Following items for “2nd gear function” can be confirmed. • Self-diagnosis status (whether the diagnosis is being performed or not) • Self-diagnostic results (OK or NG) | • Input clutch solenoid valve • Front brake solenoid valve • Direct clutch solenoid valve • High and low reverse clutch solenoid valve • Each clutch • Hydraulic control circuit |

# [AT-91] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DTC WORK SUPPORT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| DTC work support item | Description | Check item |
|---|---|---|
| 3RD GR FUNCTN P0733 | Following items for “3rd gear function” can be confirmed. • Self-diagnosis status (whether the diagnosis is being performed or not) • Self-diagnostic results (OK or NG) | • Input clutch solenoid valve • Front brake solenoid valve • Direct clutch solenoid valve • High and low reverse clutch solenoid valve • Each clutch • Hydraulic control circuit |
| 4TH GR FUNCTN P0734 | Following items for “4th gear function” can be confirmed. • Self-diagnosis status (whether the diagnosis is being performed or not) • Self-diagnostic results (OK or NG) | • Input clutch solenoid valve • Front brake solenoid valve • Direct clutch solenoid valve • High and low reverse clutch solenoid valve • Each clutch • Hydraulic control circuit |

# [AT-91] TROUBLE DIAGNOSIS › CONSULT-III Function (TRANSMISSION) › DTC WORK SUPPORT MODE › Display Items List (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| DTC work support item | Description | Check item |
|---|---|---|
| 5TH GR FUNCTN P0735 | Following items for “5th gear function” can be confirmed. • Self-diagnosis status (whether the diagnosis is being performed or not) • Self-diagnostic results (OK or NG) | • Input clutch solenoid valve • Front brake solenoid valve • Direct clutch solenoid valve • High and low reverse clutch solenoid valve • Each clutch • Hydraulic control circuit |
