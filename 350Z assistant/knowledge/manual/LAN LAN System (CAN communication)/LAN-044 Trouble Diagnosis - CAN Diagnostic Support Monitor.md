# [LAN-44 to LAN-54] TROUBLE DIAGNOSIS — CAN Diagnostic Support Monitor — 2007 350Z service manual, LAN System (CAN communication) — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LAN (LAN System (CAN communication)), LAN-44 to LAN-54 (LAN.pdf pages 44–54), parts group 00004, Revision: 2006 November. Part 1 of 4 of the topic “TROUBLE DIAGNOSIS”.

In this file: CAN Diagnostic Support Monitor (LAN-44); CAN System Specification Chart (LAN-48); CAN Communication Signal Chart (LAN-49).

# [LAN-44] TROUBLE DIAGNOSIS › CAN Diagnostic Support Monitor — 2007 350Z service manual, LAN System (CAN communication)

Use “CAN DIAG SUPPORT MNTR” for detecting the root cause.
**MONITOR ITEM LIST (CONSULT-III)**
**ECM**
          0: Error at present, 1 – 39: Error in the past (Number means the number of times the ignition switch is turned OFF→ON)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PAST | PRSNT | PAST |
| ECM | TRANSMIT DIAG | Signal transmission status | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | VDC/TCS/ABS | With VDC: Signal receiving status from the VDC/TCS/ABS control unit | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | VDC/TCS/ABS | With TCS: Signal receiving status from the ABS actuator and electric unit (control unit) | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | VDC/TCS/ABS | With ABS: Not used even though indicated |  |  |  |  |

# [LAN-44] TROUBLE DIAGNOSIS › CAN Diagnostic Support Monitor › ECM (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| ECM | METER/M&A | Signal receiving status from the unified meter and A/C amp. | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | BCM/SEC | Signal receiving status from the BCM | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | ICC | Not used even though indicated |  |  |  |  |
| ECM | HVAC | Not used even though indicated |  |  |  |  |
| ECM | TCM | Signal receiving status from the TCM | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | EPS | Not used even though indicated |  |  |  |  |

# [LAN-44] TROUBLE DIAGNOSIS › CAN Diagnostic Support Monitor › ECM (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| ECM | IPDM E/R | Signal receiving status from the IPDM E/R | OK | OK or 1 – 39* | UNKWN | 0 |
| ECM | e4WD | Not used even though indicated |  |  |  |  |
| ECM | AWD/4WD | Not used even though indicated |  |  |  |  |

*: 39 or higher number is fixed at 39 until the self-diagnosis result is erased.

# [LAN-44] TROUBLE DIAGNOSIS › CAN Diagnostic Support Monitor › VDC/TCS/ABS Control Unit — 2007 350Z service manual, LAN System (CAN communication)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PRSNT |
| ABS | INITIAL DIAG | Status of CAN controller | OK | NGCaution |
| ABS | TRANSMIT DIAG | Signal transmission status | OK | UNKWN |
| ABS | ECM | Signal receiving status from the ECM | OK | UNKWN |
| ABS | TCM | Signal receiving status from the TCM | OK | UNKWN |
| ABS | METER/M&A | Signal receiving status from the unified meter and A/C amp. | OK | UNKWN |
| ABS | STRG | Signal receiving status from the steering angle sensor | OK | UNKWN |

**CAUTION:**
**Never replace the unit even when “NG” is indicated on the “INITIAL DIAG” at this stage. Follow the trouble diagnosis procedures.**

# [LAN-45] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › TCM — 2007 350Z service manual, LAN System (CAN communication)

**NOTE:**
Replace the unit when “NG” is indicated on the “INITIAL DIAG”.

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PRSNT |
| TCM | INITIAL DIAG | Status of CAN controller | OK | NG |
| TCM | TRANSMIT DIAG | Signal transmission status | OK | UNKWN |
| TCM | ECM | Signal receiving status from the ECM | OK | UNKWN |
| TCM | VDC/TCS/ABS | With VDC: Signal receiving status from the VDC/TCS/ABS control unit | OK | UNKWN |
| TCM | VDC/TCS/ABS | Without VDC: Signal receiving status from the ABS actuator and electric unit (control unit) | OK | UNKWN |
| TCM | METER/M&A | Signal receiving status from the unified meter and A/C amp. | OK | UNKWN |
| TCM | ICC/e4WD | Not used even though indicated | Not used even though indicated | Not used even though indicated |

# [LAN-45] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › TCM (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| TCM | AWD/4WD | Not used even though indicated |  |  |

**BCM**
**NOTE:**
Replace the unit when “NG” is indicated on the “INITIAL DIAG”.

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PRSNT |
| BCM | INITIAL DIAG | Status of CAN controller | OK | NG |
| BCM | TRANSMIT DIAG | Signal transmission status | OK | UNKWN |
| BCM | ECM | Signal receiving status from the ECM | OK | UNKWN |
| BCM | IPDM E/R | Signal receiving status from the IPDM E/R | OK | UNKWN |
| BCM | METER/M&A | Signal receiving status from the unified meter and A/C amp. | OK | UNKWN |
| BCM | I-KEY | Not used even though indicated | Not used even though indicated | Not used even though indicated |

# [LAN-46] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › BCM › Unified Meter and A/C Amp. — 2007 350Z service manual, LAN System (CAN communication)

0: Error at present, 1 – 39: Error in the past (Number means the number of times the ignition switch is turned OFF→ON)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PAST | PRSNT | PAST |
| M&A | TRANSMIT DIAG | Signal transmission status | OK | OK or 1 – 39* | UNKWN | 0 |
| M&A | ECM | Signal receiving status from the ECM | OK | OK or 1 – 39* | UNKWN | 0 |
| M&A | TCM | Signal receiving status from the TCM | OK | OK or 1 – 39* | UNKWN | 0 |
| M&A | BCM/SEC | Signal receiving status from the BCM | OK | OK or 1 – 39* | UNKWN | 0 |
| M&A | VDC/TCS/ABS | With VDC: Signal receiving status from the VDC/TCS/ABS control unit | OK | OK or 1 – 39* | UNKWN | 0 |

# [LAN-46] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › BCM › Unified Meter and A/C Amp. (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| M&A | VDC/TCS/ABS | Without VDC: Signal receiving status from the ABS actuator and electric unit (control unit) | OK | OK or 1 – 39* | UNKWN | 0 |
| M&A | IPDM E/R | Not used even though indicated |  |  |  |  |
| M&A | DISPLAY | Not used even though indicated |  |  |  |  |
| M&A | I-KEY | Not used even though indicated |  |  |  |  |
| M&A | EPS | Not used even though indicated |  |  |  |  |
| M&A | AWD/4WD | Not used even though indicated |  |  |  |  |
| M&A | e4WD | Not used even though indicated |  |  |  |  |
| M&A | ICC | Not used even though indicated |  |  |  |  |

# [LAN-46] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › BCM › Unified Meter and A/C Amp. (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| M&A | LANE KEEP | Not used even though indicated |  |  |  |  |
| M&A | TIRE-P | Not used even though indicated |  |  |  |  |

*: 39 or higher number is fixed at 39 until the self-diagnosis result is erased.

# [LAN-46] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › ABS Actuator and Electric Unit (Control Unit) — 2007 350Z service manual, LAN System (CAN communication)

**Models with ABS**

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PRSNT |
| ABS | INITIAL DIAG | Status of CAN controller | OK | NGCaution |
| ABS | TRANSMIT DIAG | Signal transmission status | OK | UNKWN |
| ABS | ECM | Signal receiving status from the ECM | OK | UNKWN |

**CAUTION:**
**Never replace the unit even when “NG” is indicated on the “INITIAL DIAG” at this stage. Follow the trouble diagnosis procedures.**
**Models with TCS**

# [LAN-46] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › ABS Actuator and Electric Unit (Control Unit) (continued) — 2007 350Z service manual, LAN System (CAN communication)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal | Error |
|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PRSNT |
| ABS | INITIAL DIAG | Status of CAN controller | OK | NGCaution |
| ABS | TRANSMIT DIAG | Signal transmission status | OK | UNKWN |
| ABS | ECM | Signal receiving status from the ECM | OK | UNKWN |
| ABS | TCM | Signal receiving status from the TCM | OK | UNKWN |

**CAUTION:**
**Never replace the unit even when “NG” is indicated on the “INITIAL DIAG” at this stage. Follow the trouble diagnosis procedures.**

# [LAN-47] TROUBLE DIAGNOSIS [CAN] › CAN Diagnostic Support Monitor › IPDM E/R — 2007 350Z service manual, LAN System (CAN communication)

0: Error at present, 1 – 39: Error in the past (Number means the number of times the ignition switch is turned OFF→ON)

| ITEM | CAN DIAG SUP- PORT MNTR | Description | Normal |  | Error |  |
|---|---|---|---|---|---|---|
| ITEM | CAN DIAG SUP- PORT MNTR | Description | PRSNT | PAST | PRSNT | PAST |
| IPDM-E | TRANSMIT DIAG | Signal transmission status | OK | OK or 1 – 39* | UNKWN | 0 |
| IPDM-E | ECM | Signal receiving status from the ECM | OK | OK or 1 – 39* | UNKWN | 0 |
| IPDM-E | BCM/SEC | Signal receiving status from the BCM | OK | OK or 1 – 39* | UNKWN | 0 |

*: 39 or higher number is fixed at 39 until the self-diagnosis result is erased.

# [LAN-48] TROUBLE DIAGNOSIS [CAN] › CAN System Specification Chart — 2007 350Z service manual, LAN System (CAN communication)

Determine CAN system type from the following specification chart. Then choose the correct diagnosis sheet.
**NOTE:**
Refer to LAN-19, "CHECK OF CAN SYSTEM TYPE (HOW TO USE CAN SYSTEM TYPE SPECIFICATION CHART)"  for how to use CAN system specification chart.

| Body type | Coupe/Roadster |  |  |  |  |
|---|---|---|---|---|---|
| Axle | 2WD |  |  |  |  |
| Engine | VQ35HR |  |  |  |  |
| Transmission | M/T |  | A/T | M/T | A/T |
| Brake control | ABS | TCS |  | VDC | VDC |
| CAN system type | 1 | 2 | 3 | 4 | 5 |
| Diagnosis sheet | LAN-59 | LAN-60 | LAN-61 | LAN-62 | LAN-63 |
| CAN communication signal chart | LAN-49, "TYPE | LAN-50, "TYPE 2/TYPE 3" | LAN-50, "TYPE 2/TYPE 3" | LAN-51, "TYPE 4/TYPE 5" | LAN-51, "TYPE 4/TYPE 5" |

# [LAN-48] TROUBLE DIAGNOSIS [CAN] › CAN System Specification Chart (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Body type | Coupe/Roadster |  |  |  |  |
|---|---|---|---|---|---|
| Axle | 2WD |  |  |  |  |
| Engine | VQ35HR |  |  |  |  |
| CAN communication signal chart | 1" | LAN-50, "TYPE 2/TYPE 3" |  | LAN-51, "TYPE 4/TYPE 5" |  |

**VEHICLE EQUIPMENT IDENTIFICATION INFORMATION**
**NOTE:**
Check CAN system type from the vehicle shape and equipment.
[Figure PKID1090E. Text in the figure: Models with TCS; Models with VDC; TCS; VDC; OFF; 888.]

# [LAN-49] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart — 2007 350Z service manual, LAN System (CAN communication)

Refer to LAN-15, "How to Use CAN Communication Signal Chart"  for how to use CAN communication signal chart.
**TYPE 1**
**NOTE:**
Refer to LAN-41, "Abbreviation List"  for the abbreviations of the connecting units.
T: Transmit R: Receive

| Signal name/Connecting unit | ECM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|
| A/C compressor feedback signal | T |  | R |  |  |
| A/C compressor request signal | T |  |  |  | R |
| Accelerator pedal position signal | T |  |  | R |  |
| ASCD CRUISE lamp signal | T |  | R |  |  |
| ASCD SET lamp signal | T |  | R |  |  |
| Cooling fan speed request signal | T |  |  |  | R |
| Engine coolant temperature signal | T |  | R |  |  |
| Engine speed signal | T |  | R | R |  |
| Fuel consumption monitor signal | T |  | R |  |  |

# [LAN-49] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 1 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|
| Malfunction indicator lamp signal | T |  | R |  |  |
| A/C switch signal | R | T |  |  |  |
| Blower fan motor switch signal | R | T |  |  |  |
| Buzzer output signal |  | T | R |  |  |
| Day time running light request signal |  | T |  |  | R |
| Door switch signal |  | T | R |  | R |
| Front wiper request signal |  | T |  |  | R |
| High beam request signal |  | T | R |  | R |
| Horn chirp signal |  | T |  |  | R |
| Ignition switch signal |  | T |  |  | R |

# [LAN-49] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 1 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|
| Low beam request signal |  | T |  |  | R |
| Position lights request signal |  | T | R |  | R |
| Rear window defogger switch signal |  | T |  |  | R |
| Sleep request 1 signal |  | T | R |  |  |
| Sleep request 2 signal |  | T |  |  | R |
| Theft warning horn request signal |  | T |  |  | R |
| Tire pressure signal |  | T | R |  |  |
| Turn indicator signal |  | T | R |  |  |
| Wake up request 1 signal |  | T | R |  |  |
| Fuel level sensor signal | R |  | T |  |  |

# [LAN-49] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 1 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|
| Seat belt buckle switch signal |  | R | T |  |  |
| Vehicle speed signal | R | R | T |  |  |
| Vehicle speed signal |  |  | R | T |  |
| ABS warning lamp signal |  |  | R | T |  |
| Brake warning lamp signal |  |  | R | T |  |
| Front wiper stop position signal |  | R |  |  | T |
| High beam status signal | R |  |  |  | T |

  Hood switch signal    R    T

# [LAN-50] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 1 (continued) — 2007 350Z service manual, LAN System (CAN communication)

| Signal name/Connecting unit | ECM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|
| Low beam status signal | R |  |  |  | T |
| Rear window defogger control signal | R |  |  |  | T |

**NOTE:**
CAN data of the air bag diagnosis sensor unit is not used by usual service work, thus it is omitted.

# [LAN-50] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 — 2007 350Z service manual, LAN System (CAN communication)

**NOTE:**
Refer to LAN-41, "Abbreviation List"  for the abbreviations of the connecting units.
T: Transmit R: Receive

| Signal name/Connecting unit | ECM | TCM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|---|
| A/C compressor feedback signal | T |  |  | R |  |  |
| A/C compressor request signal | T |  |  |  |  | R |
| Accelerator pedal position signal | T | R |  |  | R |  |
| ASCD CRUISE lamp signal | T |  |  | R |  |  |
| ASCD OD cancel request signal | T | R |  |  |  |  |
| ASCD operation signal | T | R |  |  |  |  |
| ASCD SET lamp signal | T |  |  | R |  |  |
| Battery voltage signal | T | R |  |  |  |  |
| Closed throttle position signal | T | R |  |  |  |  |
| Cooling fan speed request signal | T |  |  |  |  | R |
| Engine coolant temperature signal | T |  |  | R |  |  |

# [LAN-50] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | TCM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|---|
| Engine speed signal | T | R |  | R | R |  |
| Fuel consumption monitor signal | T |  |  | R |  |  |
| Malfunction indicator lamp signal | T |  |  | R |  |  |
| Wide open throttle position signal | T | R |  |  |  |  |
| A/T CHECK indicator lamp signal |  | T |  | R |  |  |
| A/T position indicator signal |  | T |  | R | R |  |
| A/T self-diagnosis signal | R | T |  |  |  |  |
| Manual mode gear position signal |  | T |  | R |  |  |
| Manual mode indicator signal |  | T |  | R |  |  |
| Output shaft revolution signal | R | T |  |  |  |  |

# [LAN-50] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | TCM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|---|
| Turbine revolution signal | R | T |  |  |  |  |
| A/C switch signal | R |  | T |  |  |  |
| Blower fan motor switch signal | R |  | T |  |  |  |
| Buzzer output signal |  |  | T | R |  |  |
| Day time running light request signal |  |  | T |  |  | R |
| Door switch signal |  |  | T | R |  | R |
| Front wiper request signal |  |  | T |  |  | R |
| High beam request signal |  |  | T | R |  | R |
| Horn chirp signal |  |  | T |  |  | R |
| Ignition switch signal |  |  | T |  |  | R |
| Low beam request signal |  |  | T |  |  | R |

  Position lights request signal    T    R    R

# [LAN-51] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 (continued) — 2007 350Z service manual, LAN System (CAN communication)

| Signal name/Connecting unit | ECM | TCM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|---|
| Rear window defogger switch signal |  |  | T |  |  | R |
| Sleep request 1 signal |  |  | T | R |  |  |
| Sleep request 2 signal |  |  | T |  |  | R |
| Theft warning horn request signal |  |  | T |  |  | R |
| Tire pressure signal |  |  | T | R |  |  |
| Turn indicator signal |  |  | T | R |  |  |
| Wake up request 1 signal |  |  | T | R |  |  |
| Fuel level sensor signal | R |  |  | T |  |  |
| Manual mode shift down signal |  | R |  | T |  |  |
| Manual mode shift up signal |  | R |  | T |  |  |
| Manual mode signal |  | R |  | T |  |  |
| Not manual mode signal |  | R |  | T |  |  |
| Seat belt buckle switch signal |  |  | R | T |  |  |
| Stop lamp switch signal |  | R |  | T |  |  |

# [LAN-51] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | TCM | BCM | M&A | ABS | IPDM-E |
|---|---|---|---|---|---|---|
| Vehicle speed signal | R | R | R | T |  |  |
| Vehicle speed signal |  |  |  | R | T |  |
| A/T shift schedule change demand signal |  | R |  |  | T |  |
| ABS operation signal |  | R |  |  | T |  |
| ABS warning lamp signal |  |  |  | R | T |  |
| Brake warning lamp signal |  |  |  | R | T |  |
| SLIP indicator lamp signal |  |  |  | R | T |  |
| TCS OFF indicator lamp signal |  |  |  | R | T |  |
| Front wiper stop position signal |  |  | R |  |  | T |
| High beam status signal | R |  |  |  |  | T |
| Hood switch signal |  |  | R |  |  | T |
| Low beam status signal | R |  |  |  |  | T |
| Rear window defogger control signal | R |  |  |  |  | T |

**NOTE:**

# [LAN-51] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 2/TYPE 3 (continued) — 2007 350Z service manual, LAN System (CAN communication)

CAN data of the air bag diagnosis sensor unit is not used by usual service work, thus it is omitted.
**TYPE 4/TYPE 5**
**NOTE:**
Refer to LAN-41, "Abbreviation List"  for the abbreviations of the connecting units.
T: Transmit R: Receive

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| A/C compressor feedback signal | T |  |  |  | R |  |  |
| A/C compressor request signal | T |  |  |  |  |  | R |
| Accelerator pedal position signal | T | R | R |  |  |  |  |
| ASCD CRUISE lamp signal | T |  |  |  | R |  |  |
| ASCD OD cancel request signal | T |  | R |  |  |  |  |
| ASCD operation signal | T |  | R |  |  |  |  |
| ASCD SET lamp signal | T |  |  |  | R |  |  |

  Battery voltage signal    T    R

# [LAN-52] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 4/TYPE 5 (continued) — 2007 350Z service manual, LAN System (CAN communication)

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| Closed throttle position signal | T |  | R |  |  |  |  |
| Cooling fan speed request signal | T |  |  |  |  |  | R |
| Engine coolant temperature signal | T |  |  |  | R |  |  |
| Engine speed signal | T | R | R |  | R |  |  |
| Fuel consumption monitor signal | T |  |  |  | R |  |  |
| Malfunction indicator lamp signal | T |  |  |  | R |  |  |
| Wide open throttle position signal | T |  | R |  |  |  |  |
| A/T shift schedule change demand signal |  | T | R |  |  |  |  |
| ABS operation signal |  | T | R |  |  |  |  |
| ABS warning lamp signal |  | T |  |  | R |  |  |
| Brake warning lamp signal |  | T |  |  | R |  |  |
| SLIP indicator lamp signal |  | T |  |  | R |  |  |

# [LAN-52] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 4/TYPE 5 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| VDC OFF indicator lamp signal |  | T |  |  | R |  |  |
| Vehicle speed signal |  | T |  |  | R |  |  |
| Vehicle speed signal | R |  | R | R | T |  |  |
| A/T CHECK indicator lamp signal |  |  | T |  | R |  |  |
| A/T position indicator signal |  | R | T |  | R |  |  |
| A/T self-diagnosis signal | R |  | T |  |  |  |  |
| Manual mode gear position signal |  |  | T |  | R |  |  |
| Manual mode indicator signal |  |  | T |  | R |  |  |
| Output shaft revolution signal | R |  | T |  |  |  |  |
| Turbine revolution signal | R |  | T |  |  |  |  |
| A/C switch signal | R |  |  | T |  |  |  |
| Blower fan motor switch signal | R |  |  | T |  |  |  |

# [LAN-52] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 4/TYPE 5 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| Buzzer output signal |  |  |  | T | R |  |  |
| Day time running light request signal |  |  |  | T |  |  | R |
| Door switch signal |  |  |  | T | R |  | R |
| Front wiper request signal |  |  |  | T |  |  | R |
| High beam request signal |  |  |  | T | R |  | R |
| Horn chirp signal |  |  |  | T |  |  | R |
| Ignition switch signal |  |  |  | T |  |  | R |
| Low beam request signal |  |  |  | T |  |  | R |
| Position lights request signal |  |  |  | T | R |  | R |
| Rear window defogger switch signal |  |  |  | T |  |  | R |
| Sleep request 1 signal |  |  |  | T | R |  |  |
| Sleep request 2 signal |  |  |  | T |  |  | R |

# [LAN-52] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 4/TYPE 5 (continued) — 2007 350Z service manual, LAN System (CAN communication)

(table continued)

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| Theft warning horn request signal |  |  |  | T |  |  | R |
| Tire pressure signal |  |  |  | T | R |  |  |
| Turn indicator signal |  |  |  | T | R |  |  |
| Wake up request 1 signal |  |  |  | T | R |  |  |
| Fuel level sensor signal | R |  |  |  | T |  |  |
| Manual mode shift down signal |  |  | R |  | T |  |  |

  Manual mode shift up signal    R    T

# [LAN-53] TROUBLE DIAGNOSIS [CAN] › CAN Communication Signal Chart › TYPE 4/TYPE 5 (continued) — 2007 350Z service manual, LAN System (CAN communication)

| Signal name/Connecting unit | ECM | ABS | TCM | BCM | M&A | STRG | IPDM-E |
|---|---|---|---|---|---|---|---|
| Manual mode signal |  |  | R |  | T |  |  |
| Not manual mode signal |  |  | R |  | T |  |  |
| Seat belt buckle switch signal |  |  |  | R | T |  |  |
| Stop lamp switch signal |  |  | R |  | T |  |  |
| Steering angle sensor signal |  | R |  |  |  | T |  |
| Front wiper stop position signal |  |  |  | R |  |  | T |
| High beam status signal | R |  |  |  |  |  | T |
| Hood switch signal |  |  |  | R |  |  | T |
| Low beam status signal | R |  |  |  |  |  | T |
| Rear window defogger control signal | R |  |  |  |  |  | T |

**NOTE:**
CAN data of the air bag diagnosis sensor unit is not used by usual service work, thus it is omitted.
