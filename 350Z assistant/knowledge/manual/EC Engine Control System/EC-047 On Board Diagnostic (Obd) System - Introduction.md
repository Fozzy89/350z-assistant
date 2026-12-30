# [EC-47 to EC-59] ON BOARD DIAGNOSTIC (OBD) SYSTEM — Introduction — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-47 to EC-59 (EC.pdf pages 47–59), parts group 00028, Revision: 2006 November. Part 1 of 3 of the topic “ON BOARD DIAGNOSTIC (OBD) SYSTEM”.

In this file: Introduction (EC-47); Two Trip Detection Logic (EC-47); Emission-related Diagnostic Information (EC-48).

# [EC-47] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Introduction — 2007 350Z service manual, Engine Control System

The ECM has an on board diagnostic system, which detects malfunctions related to engine sensors or actuators. The ECM also records various emission-related diagnostic information including:

| Emission-related diagnostic information | Diagnostic service |
|---|---|
| Diagnostic Trouble Code (DTC) | Service $03 of SAE J1979 |
| Freeze Frame data | Service $02 of SAE J1979 |
| System Readiness Test (SRT) code | Service $01 of SAE J1979 |
| 1st Trip Diagnostic Trouble Code (1st Trip DTC) | Service $07 of SAE J1979 |
| 1st Trip Freeze Frame data |  |
| Test values and Test limits | Service $06 of SAE J1979 |
| Calibration ID | Service $09 of SAE J1979 |

The above information can be checked using procedures listed in the table below.
×: Applicable —: Not applicable

# [EC-47] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Introduction (continued) — 2007 350Z service manual, Engine Control System

|  | DTC | 1st trip DTC | Freeze Frame data | 1st trip Freeze Frame data | SRT status | SRT code | Test value |
|---|---|---|---|---|---|---|---|
| CONSULT-III | × | × | × | × | × | × | — |
| GST | × | × | × | — | × | × | × |
| ECM | × | × * | — | — | × | — | — |

*: When DTC and 1st trip DTC simultaneously appear on the display, they cannot be clearly distinguished from each other.
The malfunction indicator lamp (MIL) on the instrument panel lights up when the same malfunction is detected in two consecutive trips (Two trip detection logic), or when the ECM enters fail-safe mode. (Refer to EC-89, "Fail-safe Chart" .)

# [EC-47] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Two Trip Detection Logic — 2007 350Z service manual, Engine Control System

When a malfunction is detected for the 1st time, 1st trip DTC and 1st trip Freeze Frame data are stored in the ECM memory. The MIL will not light up at this stage. <1st trip> If the same malfunction is detected again during the next drive, the DTC and Freeze Frame data are stored in the ECM memory, and the MIL lights up. The MIL lights up at the same time when the DTC is stored. <2nd trip> The “trip” in the “Two Trip Detection Logic” means a driving mode in which self-diagnosis is performed during vehicle operation. Specific on board diagnostic items will cause the ECM to light up or blink the MIL, and store DTC and Freeze Frame data, even in the 1st trip, as shown below.
×: Applicable —: Not applicable

# [EC-47] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Two Trip Detection Logic (continued) — 2007 350Z service manual, Engine Control System

| Items | MIL |  |  |  | DTC |  | 1st trip DTC |  |
|---|---|---|---|---|---|---|---|---|
| Items | 1st trip | 1st trip | 2nd trip | 2nd trip | 1st trip displaying | 2nd trip displaying | 1st trip displaying | 2nd trip displaying |
| Items | Blinking | Lighting up | Blinking | Lighting up | 1st trip displaying | 2nd trip displaying | 1st trip displaying | 2nd trip displaying |
| Misfire (Possible three way catalyst damage) — DTC: P0300 - P0306 is being detected | × | — | — | — | — | — | × | — |
| Misfire (Possible three way catalyst damage) — DTC: P0300 - P0306 is being detected | — | — | × | — | — | × | — | — |
| One trip detection diagnoses (Refer to EC-48, "EMISSION- RELATED DIAGNOSTIC INFOR- MATION ITEMS" .) | — | × | — | — | × | — | — | — |

# [EC-47] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Two Trip Detection Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items | MIL |  |  |  | DTC |  | 1st trip DTC |  |
|---|---|---|---|---|---|---|---|---|
| Items | 1st trip | 1st trip | 2nd trip | 2nd trip | 1st trip displaying | 2nd trip displaying | 1st trip displaying | 2nd trip displaying |
| Items | Blinking | Lighting up | Blinking | Lighting up | 1st trip displaying | 2nd trip displaying | 1st trip displaying | 2nd trip displaying |
| Except above | — | — | — | × | — | × | × | — |

When there is an open circuit on MIL circuit, the ECM cannot warn the driver by lighting up MIL when there is malfunction on engine control system.

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Two Trip Detection Logic (continued) — 2007 350Z service manual, Engine Control System

Therefore, when electrical controlled throttle and part of ECM related diagnoses are continuously detected as NG for 5 trips, ECM warns the driver that engine control system malfunctions and MIL circuit is open by means of operating fail-safe function. The fail-safe function also operates when above diagnoses except MIL circuit are detected and demands the driver to repair the malfunction.
  Engine operating condition in fail-safe mode    Engine speed will not rise more than 2,500 rpm due to the fuel cut

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS — 2007 350Z service manual, Engine Control System

×: Applicable —: Not applicable

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| Items (CONSULT-III screen terms) | CONSULT-III GST*² | ECM*³ | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
| CAN COMM CIRCUIT | U1000 | 1000*⁵ | — | — | 1 | × | EC-151 |
| CAN COMM CIRCUIT | U1001 | 1001*⁵ | — | — | 2 | — | EC-151 |
| CONTROL UNIT(CAN) | U1010 | 1010 | — | — | 1 (A/T) | × (A/T) | EC-154 |
| CONTROL UNIT(CAN) | U1010 | 1010 | — | — | 2 (M/T) | — (M/T) | EC-154 |

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| NO DTC IS DETECTED. FURTHER TESTING MAY BE REQUIRED. | P0000 | 0000 | — | — | — | Flashing*⁷ | EC-63 |
| INT/V TIM CONT-B1 | P0011 | 0011 | — | — | 2 | × | EC-156 |
| EXH/V TIM CONT-B1 | P0014 | 0014 | — | — | 2 | × | EC-160 |
| INT/V TIM CONT-B2 | P0021 | 0021 | — | — | 2 | × | EC-156 |
| EXH/V TIM CONT-B2 | P0024 | 0024 | — | — | 2 | × | EC-160 |
| A/F SEN1 HTR (B1) | P0031 | 0031 | — | × | 2 | × | EC-165 |

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| A/F SEN1 HTR (B1) | P0032 | 0032 | — | × | 2 | × | EC-165 |
| HO2S2 HTR (B1) | P0037 | 0037 | — | × | 2 | × | EC-173 |
| HO2S2 HTR (B1) | P0038 | 0038 | — | × | 2 | × | EC-173 |
| A/F SEN1 HTR (B2) | P0051 | 0051 | — | × | 2 | × | EC-165 |
| A/F SEN1 HTR (B2) | P0052 | 0052 | — | × | 2 | × | EC-165 |
| HO2S2 HTR (B2) | P0057 | 0057 | — | × | 2 | × | EC-173 |

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| HO2S2 HTR (B2) | P0058 | 0058 | — | × | 2 | × | EC-173 |
| INT/V TIM V/CIR-B1 | P0075 | 0075 | — | — | 2 | × | EC-183 |
| EX V/T MGT/RTDR-B1 | P0078 | 0078 | — | — | 2 | × | EC-190 |
| INT/V TIM V/CIR-B2 | P0081 | 0081 | — | — | 2 | × | EC-183 |
| EX V/T MGT/RTDR-B2 | P0084 | 0084 | — | — | 2 | × | EC-190 |
| MAF SEN/CIRCUIT-B1 | P0101 | 0101 | — | — | 2 | × | EC-197 |

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| MAF SEN/CIRCUIT-B1 | P0102 | 0102 | — | — | 1 | × | EC-208 |
| MAF SEN/CIRCUIT-B1 | P0103 | 0103 | — | — | 1 | × | EC-208 |
| MAF SEN/CIRCUIT-B2 | P010B | 010B | — | — | 2 | × | EC-197 |
| MAF SEN/CIRCUIT-B2 | P010C | 010C | — | — | 1 | × | EC-208 |
| MAF SEN/CIRCUIT-B2 | P010D | 010D | — | — | 1 | × | EC-208 |
| IAT SEN/CIRCUIT-B1 | P0112 | 0112 | — | — | 2 | × | EC-218 |
| IAT SEN/CIRCUIT-B1 | P0113 | 0113 | — | — | 2 | × | EC-218 |

# [EC-48] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| ECT SEN/CIRC | P0117 | 0117 | — | — | 1 | × | EC-223 |
| ECT SEN/CIRC | P0118 | 0118 | — | — | 1 | × | EC-223 |
| TP SEN 2/CIRC-B1 | P0122 | 0122 | — | — | 1 | × | EC-229 |

TP SEN 2/CIRC-B1    P0123    0123    —    —    1    ×    EC-229

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| Items (CONSULT-III screen terms) | CONSULT-III GST*² | ECM*³ | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
| ECT SENSOR | P0125 | 0125 | — | — | 2 | × | EC-239 |
| IAT SENSOR-B1 | P0127 | 0127 | — | — | 2 | × | EC-243 |
| THERMSTAT FNCTN | P0128 | 0128 | — | — | 2 | × | EC-246 |
| A/F SENSOR1 (B1) | P0130 | 0130 | — | × | 2 | × | EC-248 |
| A/F SENSOR1 (B1) | P0131 | 0131 | — | × | 2 | × | EC-257 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| A/F SENSOR1 (B1) | P0132 | 0132 | — | × | 2 | × | EC-266 |
| A/F SENSOR1 (B1) | P0133 | 0133 | × | × | 2 | × | EC-275 |
| HO2S2 (B1) | P0137 | 0137 | × | × | 2 | × | EC-287 |
| HO2S2 (B1) | P0138 | 0138 | × | × | 2 | × | EC-298 |
| HO2S2 (B1) | P0139 | 0139 | × | × | 2 | × | EC-313 |
| A/F SENSOR1 (B2) | P0150 | 0150 | — | × | 2 | × | EC-248 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| A/F SENSOR1 (B2) | P0151 | 0151 | — | × | 2 | × | EC-257 |
| A/F SENSOR1 (B2) | P0152 | 0152 | — | × | 2 | × | EC-266 |
| A/F SENSOR1 (B2) | P0153 | 0153 | × | × | 2 | × | EC-275 |
| HO2S2 (B2) | P0157 | 0157 | × | × | 2 | × | EC-287 |
| HO2S2 (B2) | P0158 | 0158 | × | × | 2 | × | EC-298 |
| HO2S2 (B2) | P0159 | 0159 | × | × | 2 | × | EC-313 |
| FUEL SYS-LEAN-B1 | P0171 | 0171 | — | — | 2 | × | EC-324 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| FUEL SYS-RICH-B1 | P0172 | 0172 | — | — | 2 | × | EC-334 |
| FUEL SYS-LEAN-B2 | P0174 | 0174 | — | — | 2 | × | EC-324 |
| FUEL SYS-RICH-B2 | P0175 | 0175 | — | — | 2 | × | EC-334 |
| FTT SENSOR | P0181 | 0181 | — | — | 2 | × | EC-344 |
| FTT SEN/CIRCUIT | P0182 | 0182 | — | — | 2 | × | EC-348 |
| FTT SEN/CIRCUIT | P0183 | 0183 | — | — | 2 | × | EC-348 |
| EOT SENSOR | P0196 | 0196 | — | — | 2 | × | EC-352 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| EOT SEN/CIRCUIT | P0197 | 0197 | — | — | 2 | × | EC-239 |
| EOT SEN/CIRCUIT | P0198 | 0198 | — | — | 2 | × | EC-239 |
| TP SEN 1/CIRC-B1 | P0222 | 0222 | — | — | 1 | × | EC-361 |
| TP SEN 1/CIRC-B1 | P0223 | 0223 | — | — | 1 | × | EC-361 |
| TP SEN 2/CIRC-B2 | P0227 | 0227 | — | — | 1 | × | EC-229 |
| TP SEN 2/CIRC-B2 | P0228 | 0228 | — | — | 1 | × | EC-229 |
| MULTI CYL MISFIRE | P0300 | 0300 | — | — | 2 | × | EC-371 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| CYL 1 MISFIRE | P0301 | 0301 | — | — | 2 | × | EC-371 |
| CYL 2 MISFIRE | P0302 | 0302 | — | — | 2 | × | EC-371 |
| CYL 3 MISFIRE | P0303 | 0303 | — | — | 2 | × | EC-371 |
| CYL 4 MISFIRE | P0304 | 0304 | — | — | 2 | × | EC-371 |
| CYL 5 MISFIRE | P0305 | 0305 | — | — | 2 | × | EC-371 |
| CYL 6 MISFIRE | P0306 | 0306 | — | — | 2 | × | EC-371 |
| KNOCK SEN/CIRC-B1 | P0327 | 0327 | — | — | 2 | — | EC-379 |
| KNOCK SEN/CIRC-B1 | P0328 | 0328 | — | — | 2 | — | EC-379 |

# [EC-49] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| KNOCK SEN/CIRC-B2 | P0332 | 0332 | — | — | 2 | — | EC-379 |
| KNOCK SEN/CIRC-B2 | P0333 | 0333 | — | — | 2 | — | EC-379 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| Items (CONSULT-III screen terms) | CONSULT-III GST*² | ECM*³ | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
| CKP SEN/CIRCUIT | P0335 | 0335 | — | — | 2 | × | EC-386 |
| CMP SEN/CIRC-B1 | P0340 | 0340 | — | — | 2 | × | EC-394 |
| CMP SEN/CIRC-B2 | P0345 | 0345 | — | — | 2 | × | EC-394 |
| TW CATALYST SYS-B1 | P0420 | 0420 | × | × | 2 | × | EC-406 |
| TW CATALYST SYS-B2 | P0430 | 0430 | × | × | 2 | × | EC-406 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| EVAP PURG FLOW/MON | P0441 | 0441 | × | × | 2 | × | EC-411 |
| EVAP SMALL LEAK | P0442 | 0442 | × | × | 2 | × | EC-416 |
| PURG VOLUME CONT/V | P0443 | 0443 | — | — | 2 | × | EC-423 |
| PURG VOLUME CONT/V | P0444 | 0444 | — | — | 2 | × | EC-431 |
| PURG VOLUME CONT/V | P0445 | 0445 | — | — | 2 | × | EC-431 |
| VENT CONTROL VALVE | P0447 | 0447 | — | — | 2 | × | EC-437 |
| VENT CONTROL VALVE | P0448 | 0448 | — | — | 2 | × | EC-444 |
| EVAP SYS PRES SEN | P0451 | 0451 | — | — | 2 | × | EC-450 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| EVAP SYS PRES SEN | P0452 | 0452 | — | — | 2 | × | EC-456 |
| EVAP SYS PRES SEN | P0453 | 0453 | — | — | 2 | × | EC-465 |
| EVAP GROSS LEAK | P0455 | 0455 | — | — | 2 | × | EC-475 |
| EVAP VERY SML LEAK | P0456 | 0456 | ×*⁴ | × | 2 | × | EC-482 |
| FUEL LEV SEN SLOSH | P0460 | 0460 | — | — | 2 | × | EC-490 |
| FUEL LEVEL SENSOR | P0461 | 0461 | — | — | 2 | × | EC-492 |
| FUEL LEVL SEN/CIRC | P0462 | 0462 | — | — | 2 | × | EC-494 |
| FUEL LEVL SEN/CIRC | P0463 | 0463 | — | — | 2 | × | EC-494 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| VEH SPEED SEN/CIRC*⁶ | P0500 | 0500 | — | — | 2 | × | EC-496 |
| ISC SYSTEM | P0506 | 0506 | — | — | 2 | × | EC-498 |
| ISC SYSTEM | P0507 | 0507 | — | — | 2 | × | EC-500 |
| PW ST P SEN/CIRC | P0550 | 0550 | — | — | 2 | — | EC-502 |
| ECM BACK UP/CIRCUIT | P0603 | 0603 | — | — | 2 | × | EC-508 |
| ECM | P0605 | 0605 | — | — | 1 or 2 | × or — | EC-512 |
| SENSOR POWER/CIRC | P0643 | 0643 | — | — | 1 | × | EC-514 |
| TCM | P0700 | 0700 | — | — | 1 | × | AT-101 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| PNP SW/CIRC | P0705 | 0705 | — | — | 2 | × | AT-102 |
| ATF TEMP SEN/CIRC | P0710 | 0710 | — | — | 2 | × | AT-134 |
| TURBINE SENSOR | P0717 | 0717 | — | — | 2 | × | AT-113 |
| VEH SPD SEN/CIR AT*⁶ | P0720 | 0720 | — | — | 2 | × | AT-108 |
| A/T 1ST GR FNCTN | P0731 | 0731 | — | — | 2 | × | AT-115 |
| A/T 2ND GR FNCTN | P0732 | 0732 | — | — | 2 | × | AT-117 |
| A/T 3RD GR FNCTN | P0733 | 0733 | — | — | 2 | × | AT-119 |

# [EC-50] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| A/T 4TH GR FNCTN | P0734 | 0734 | — | — | 2 | × | AT-121 |
| A/T 5TH GR FNCTN | P0735 | 0735 | — | — | 2 | × | AT-123 |
| TCC SOLENOID/CIRC | P0740 | 0740 | — | — | 2 | × | AT-125 |
| A/T TCC S/V FNCTN | P0744 | 0744 | — | — | 2 | × | AT-127 |
| L/PRESS SOL/CIRC | P0745 | 0745 | — | — | 2 | × | AT-129 |

P-N POS SW/CIRCUIT    P0850    0850    —    —    2    ×    EC-520

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| Items (CONSULT-III screen terms) | CONSULT-III GST*² | ECM*³ | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
| EXH TIM SEN/CIR-B1 | P1078 | 1078 | — | — | 2 | × | EC-528 |
| EXH TIM SEN/CIR-B2 | P1084 | 1084 | — | — | 2 | × | EC-528 |
| CLOSED LOOP-B1 | P1148 | 1148 | — | — | 1 | × | EC-540 |
| CLOSED LOOP-B2 | P1168 | 1168 | — | — | 1 | × | EC-540 |
| TCS C/U FUNCTN | P1211 | 1211 | — | — | 2 | — | EC-541 |

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| TCS/CIRC | P1212 | 1212 | — | — | 2 | — | EC-542 |
| ENG OVER TEMP | P1217 | 1217 | — | — | 1 | × | EC-543 |
| CTP LEARNING-B1 | P1225 | 1225 | — | — | 2 | — | EC-557 |
| CTP LEARNING-B1 | P1226 | 1226 | — | — | 2 | — | EC-559 |
| ETC FUNCTION/CIRC-B2 | P1233 | 1233 | — | — | 1 | × | EC-561 |
| CTP LEARNING-B2 | P1234 | 1234 | — | — | 2 | — | EC-557 |
| CTP LEARNING-B2 | P1235 | 1235 | — | — | 2 | — | EC-559 |

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| ETC MOT-B2 | P1236 | 1236 | — | — | 1 | × | EC-571 |
| ETC ACTR-B2 | P1238 | 1238 | — | — | 1 | × | EC-580 |
| TP SENSOR-B2 | P1239 | 1239 | — | — | 1 | × | EC-582 |
| ETC MOT PWR-B2 | P1290 | 1290 | — | — | 1 | × | EC-592 |
| COLD START CONTROL | P1421 | 1421 | — | — | 2 | × | EC-600 |
| ASCD SW | P1564 | 1564 | — | — | 1 | — | EC-602 |
| ASCD BRAKE SW | P1572 | 1572 | — | — | 1 | — | EC-610 |
| ASCD VHL SPD SEN | P1574 | 1574 | — | — | 1 | — | EC-625 |

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| NATS MALFUNCTION | P1610 - P1615 | 1610 - 1615 | — | — | 2 | — | EC-46 |
| IN PULY SPEED | P1715 | 1715 | — | — | 2 | — | EC-627 |
| A/T INTERLOCK | P1730 | 1730 | — | — | 1 | × | AT-141 |
| I/C SOLENOID/CIRC | P1752 | 1752 | — | — | 1 | × | AT-145 |
| FR/B SOLENOID/CIRC | P1757 | 1757 | — | — | 1 | × | AT-147 |
| D/C SOLENOID/CIRC | P1762 | 1762 | — | — | 1 | × | AT-149 |
| HLR/C SOL/CIRC | P1767 | 1767 | — | — | 1 | × | AT-151 |

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| LC/B SOLENOID/CIRC | P1772 | 1772 | — | — | 1 | × | AT-153 |
| LC/B SOLENOID FNCT | P1774 | 1774 | — | — | 1 | × | AT-155 |
| BRAKE SW/CIRCUIT | P1805 | 1805 | — | — | 2 | — | EC-628 |
| ETC MOT PWR-B1 | P2100 | 2100 | — | — | 1 | × | EC-592 |
| ETC FUNCTION/CIRC-B1 | P2101 | 2101 | — | — | 1 | × | EC-561 |
| ETC MOT PWR | P2103 | 2103 | — | — | 1 | × | EC-592 |
| ETC MOT-B1 | P2118 | 2118 | — | — | 1 | × | EC-571 |

# [EC-51] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| ETC ACTR-B1 | P2119 | 2119 | — | — | 1 | × | EC-580 |
| APP SEN 1/CIRC | P2122 | 2122 | — | — | 1 | × | EC-633 |
| APP SEN 1/CIRC | P2123 | 2123 | — | — | 1 | × | EC-633 |
| APP SEN 2/CIRC | P2127 | 2127 | — | — | 1 | × | EC-641 |
| APP SEN 2/CIRC | P2128 | 2128 | — | — | 1 | × | EC-641 |
| TP SENSOR2/CIRC-B2 | P2132 | 2132 | — | — | 1 | × | EC-361 |
| TP SENSOR2/CIRC-B2 | P2133 | 2133 | — | — | 1 | × | EC-361 |

  TP SENSOR-B1    P2135    2135    —    —    1    ×    EC-582

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

| Items (CONSULT-III screen terms) | DTC*¹ |  | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
|---|---|---|---|---|---|---|---|
| Items (CONSULT-III screen terms) | CONSULT-III GST*² | ECM*³ | SRT code | Test value/ Test limit (GST only) | Trip | MIL lighting up | Reference page |
| APP SENSOR | P2138 | 2138 | — | — | 1 | × | EC-650 |
| A/F SENSOR1 (B1) | P2A00 | 2A00 | — | × | 2 | × | EC-659 |
| A/F SENSOR1 (B2) | P2A03 | 2A03 | — | × | 2 | × | EC-659 |

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS (continued) — 2007 350Z service manual, Engine Control System

*1: 1st trip DTC No. is the same as DTC No. *2: This number is prescribed by SAE J2012. *3: In Diagnostic Test Mode II (Self-diagnostic results), this number is controlled by NISSAN. *4: SRT code will not be set if the self-diagnostic result is NG. *5: The troubleshooting for this DTC needs CONSULT-III. *6: When the fail-safe operations for both self-diagnoses occur, the MIL illuminates. *7: When the ECM is in the mode of displaying SRT status, MIL may flash. For the details, refer to EC-56, "How to Display SRT Status" .

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › DTC AND 1ST TRIP DTC — 2007 350Z service manual, Engine Control System

The 1st trip DTC (whose number is the same as the DTC number) is displayed for the latest self-diagnostic results obtained. If the ECM memory was cleared previously, and the 1st trip DTC did not reoccur, the 1st trip DTC will not be displayed. If a malfunction is detected during the 1st trip, the 1st trip DTC is stored in the ECM memory. The MIL will not light up (two trip detection logic). If the same malfunction is not detected in the 2nd trip (meeting the required driving pattern), the 1st trip DTC is cleared from the ECM memory. If the same malfunction is detected in the 2nd trip, both the 1st trip DTC and DTC are stored in the ECM memory and the MIL lights up. In other words, the DTC is stored in the ECM memory and the MIL lights up when the same malfunction occurs in two consecutive trips. If a 1st trip DTC is stored and a non-diagnostic operation is performed between the 1st and 2nd trips, only the 1st trip DTC will continue to be stored.

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › DTC AND 1ST TRIP DTC (continued) — 2007 350Z service manual, Engine Control System

For malfunctions that blink or light up the MIL during the 1st trip, the DTC and 1st trip DTC are stored in the ECM memory. Procedures for clearing the DTC and the 1st trip DTC from the ECM memory are described in EC-61, "HOW TO ERASE EMISSION-RELATED DIAGNOSTIC INFORMATION" . For malfunctions in which 1st trip DTCs are displayed, refer to EC-48, "EMISSION-RELATED DIAGNOSTIC INFORMATION ITEMS" . These items are required by legal regulations to continuously monitor the system/ component. In addition, the items monitored non-continuously are also displayed on CONSULT-III. 1st trip DTC is specified in Service $07 of SAE J1979. 1st trip DTC detection occurs without lighting up the MIL and therefore does not warn the driver of a malfunction. However, 1st trip DTC detection will not prevent the vehicle from being tested, for example during Inspection/Maintenance (I/M) tests.

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › DTC AND 1ST TRIP DTC (continued) — 2007 350Z service manual, Engine Control System

When a 1st trip DTC is detected, check, print out or write down and erase (1st trip) DTC and Freeze Frame data as specified in Work Flow procedure Step 2, refer to EC-82, "WORK FLOW" . Then perform DTC Confirmation Procedure or Overall Function Check to try to duplicate the malfunction. If the malfunction is duplicated, the item requires repair.
**How to Read DTC and 1st Trip DTC**
DTC and 1st trip DTC can be read by the following methods.
  **With CONSULT-III With GST**
CONSULT-III or GST (Generic Scan Tool) Examples: P0340, P0850, P1148, etc. These DTCs are prescribed by SAE J2012. (CONSULT-III also displays the malfunctioning component or system.)
  **No Tools**
The number of blinks of the MIL in the Diagnostic Test Mode II (Self-Diagnostic Results) indicates the DTC. Example: 0340, 0850, 1148, etc. These DTCs are controlled by NISSAN.
• 1st trip DTC No. is the same as DTC No.

# [EC-52] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › DTC AND 1ST TRIP DTC › How to Read DTC and 1st Trip DTC (continued) — 2007 350Z service manual, Engine Control System

• Output of a DTC indicates a malfunction. However, GST or the Diagnostic Test Mode II do not indicate whether the malfunction is still occurring or has occurred in the past and has returned to normal. CONSULT-III can identify malfunction status as shown below. Therefore, using CONSULT-III (if available) is recommended.
A sample of CONSULT-III display for DTC and 1st trip DTC is shown below. DTC or 1st trip DTC of a malfunction is displayed in “SELF-DIAGNOSTIC RESULTS” mode of CONSULT-III. Time data indicates how many times the vehicle was driven after the last detection of a DTC.

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › DTC AND 1ST TRIP DTC › How to Read DTC and 1st Trip DTC (continued) — 2007 350Z service manual, Engine Control System

If the DTC is being detected currently, the time data will be [0]. If a 1st trip DTC is stored in the ECM, the time data will be [1t].
**FREEZE FRAME DATA AND 1ST TRIP FREEZE FRAME DATA**

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › FREEZE FRAME DATA AND 1ST TRIP FREEZE FRAME DATA (continued) — 2007 350Z service manual, Engine Control System

The ECM records the driving conditions such as fuel system status, calculated load value, engine coolant temperature, short term fuel trim, long term fuel trim, engine speed, vehicle speed, absolute throttle position, base fuel schedule and intake air temperature at the moment a malfunction is detected. Data which are stored in the ECM memory, along with the 1st trip DTC, are called 1st trip freeze frame data. The data, stored together with the DTC data, are called freeze frame data and displayed on CONSULT-III or GST. The 1st trip freeze frame data can only be displayed on the CONSULT-III screen, not on the GST. For details, see EC-119, "Freeze Frame Data and 1st Trip Freeze Frame Data" . Only one set of freeze frame data (either 1st trip freeze frame data or freeze frame data) can be stored in the ECM. 1st trip freeze frame data is stored in the ECM memory along with the 1st trip DTC. There is no priority for 1st trip freeze frame data and it is updated each time a different 1st trip DTC is detected. However, once freeze frame data (2nd trip detection/MIL on) is stored in the ECM memory, 1st trip freeze frame data is no longer stored. Remember, only one set of freeze frame data can be stored in the ECM. The ECM has the following priorities to update the data.

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › FREEZE FRAME DATA AND 1ST TRIP FREEZE FRAME DATA (continued) — 2007 350Z service manual, Engine Control System

| Priority | Items |  |
|---|---|---|
| 1 | Freeze frame data | Misfire — DTC: P0300 - P0306 Fuel Injection System Function — DTC: P0171, P0172, P0174, P0175 |
| 2 | Freeze frame data | Except the above items (Includes A/T related items) |
| 3 | 1st trip freeze frame data | 1st trip freeze frame data |

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › FREEZE FRAME DATA AND 1ST TRIP FREEZE FRAME DATA (continued) — 2007 350Z service manual, Engine Control System

For example, the EGR malfunction (Priority: 2) was detected and the freeze frame data was stored in the 2nd trip. After that when the misfire (Priority: 1) is detected in another trip, the freeze frame data will be updated from the EGR malfunction to the misfire. The 1st trip freeze frame data is updated each time a different malfunction is detected. There is no priority for 1st trip freeze frame data. However, once freeze frame data is stored in the ECM memory, 1st trip freeze data is no longer stored (because only one freeze frame data or 1st trip freeze frame data can be stored in the ECM). If freeze frame data is stored in the ECM memory and freeze frame data with the same priority occurs later, the first (original) freeze frame data remains unchanged in the ECM memory. Both 1st trip freeze frame data and freeze frame data (along with the DTCs) are cleared when the ECM memory is erased. Procedures for clearing the ECM memory are described in EC-61, "HOW TO ERASE EMIS- SION-RELATED DIAGNOSTIC INFORMATION" .

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SYSTEM READINESS TEST (SRT) CODE — 2007 350Z service manual, Engine Control System

System Readiness Test (SRT) code is specified in Service $01 of SAE J1979. As part of an enhanced emissions test for Inspection & Maintenance (I/M), certain states require the status of SRT be used to indicate whether the ECM has completed self-diagnosis of major emission systems and components. Completion must be verified in order for the emissions inspection to proceed. If a vehicle is rejected for a State emissions inspection due to one or more SRT items indicating “INCMP”, use the information in this Service Manual to set the SRT to “CMPLT”. In most cases the ECM will automatically complete its self-diagnosis cycle during normal usage, and the SRT status will indicate “CMPLT” for each application system. Once set as “CMPLT”, the SRT status remains “CMPLT” until the self-diagnosis memory is erased. Occasionally, certain portions of the self-diagnostic test may not be completed as a result of the customer's normal driving pattern; the SRT will indicate “INCMP” for these items.
**NOTE:**

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SYSTEM READINESS TEST (SRT) CODE (continued) — 2007 350Z service manual, Engine Control System

The SRT will also indicate “INCMP” if the self-diagnosis memory is erased for any reason or if the ECM memory power supply is interrupted for several hours. If, during the state emissions inspection, the SRT indicates “CMPLT” for all test items, the inspector will continue with the emissions test. However, if the SRT indicates “INCMP” for one or more of the SRT items the vehicle is returned to the customer untested.
**NOTE:**
If MIL is ON during the state emissions inspection, the vehicle is also returned to the customer untested even though the SRT indicates “CMPLT” for all test items. Therefore, it is important to check SRT (“CMPLT”) and DTC (No DTCs) before the inspection.

# [EC-53] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Item — 2007 350Z service manual, Engine Control System

The table below shows required self-diagnostic items to set the SRT to “CMPLT”.

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Item (continued) — 2007 350Z service manual, Engine Control System

| SRT item (CONSULT-III indication) | Performance Priority* | Required self-diagnostic items to set the SRT to “CMPLT” | Corresponding DTC No. |
|---|---|---|---|
| CATALYST | 2 | Three way catalyst function | P0420, P0430 |
| EVAP SYSTEM | 1 | EVAP control system | P0442 |
| EVAP SYSTEM | 2 | EVAP control system | P0456 |
| EVAP SYSTEM | 2 | EVAP control system purge flow monitoring | P0441 |
| HO2S | 2 | Air fuel ratio (A/F) sensor 1 | P0133, P0153 |
| HO2S | 2 | Heated oxygen sensor 2 | P0139, P0159 |
| HO2S | 2 | Heated oxygen sensor 2 | P0137, P0157 |
| HO2S | 2 | Heated oxygen sensor 2 | P0138, P0158 |

*: If completion of several SRTs is required, perform driving patterns (DTC confirmation procedure), one by one based on the priority for models with CONSULT-III.

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing — 2007 350Z service manual, Engine Control System

SRT is set as “CMPLT” after self-diagnosis has been performed one or more times. Completion of SRT is done regardless of whether the result is OK or NG. The set timing is different between OK and NG results and is shown in the table below.

| Self-diagnosis result |  | Example |  |  |  |  |
|---|---|---|---|---|---|---|
| Self-diagnosis result |  | Diagnosis | Ignition cycle ← ON → OFF ← ON → OFF ← ON → OFF ← ON → |  |  |  |
| All OK | Case 1 | P0400 | OK (1) | — (1) | OK (2) | — (2) |
| All OK | Case 1 | P0402 | OK (1) | — (1) | — (1) | OK (2) |
| All OK | Case 1 | P1402 | OK (1) | OK (2) | — (2) | — (2) |
| All OK | Case 1 | SRT of EGR | “CMPLT” | “CMPLT” | “CMPLT” | “CMPLT” |

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Self-diagnosis result |  | Example |  |  |  |  |
|---|---|---|---|---|---|---|
| Self-diagnosis result |  | Diagnosis | Ignition cycle ← ON → OFF ← ON → OFF ← ON → OFF ← ON → |  |  |  |
| All OK | Case 1 | P0400 | OK (1) | — (1) | OK (2) | — (2) |
| All OK | Case 2 | P0400 | OK (1) | — (1) | — (1) | — (1) |
| All OK | Case 2 | P0402 | — (0) | — (0) | OK (1) | — (1) |
| All OK | Case 2 | P1402 | OK (1) | OK (2) | — (2) | — (2) |

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Self-diagnosis result |  | Example |  |  |  |  |
|---|---|---|---|---|---|---|
| Self-diagnosis result |  | Diagnosis | Ignition cycle ← ON → OFF ← ON → OFF ← ON → OFF ← ON → |  |  |  |
| All OK | Case 1 | P0400 | OK (1) | — (1) | OK (2) | — (2) |
| All OK | Case 2 | SRT of EGR | “INCMP” | “INCMP” | “CMPLT” | “CMPLT” |
| NG exists | Case 3 | P0400 | OK | OK | — | — |
| NG exists | Case 3 | P0402 | — | — | — | — |
| NG exists | Case 3 | P1402 | NG | — | NG | NG (Consecutive NG) |

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Self-diagnosis result |  | Example |  |  |  |  |
|---|---|---|---|---|---|---|
| Self-diagnosis result |  | Diagnosis | Ignition cycle ← ON → OFF ← ON → OFF ← ON → OFF ← ON → |  |  |  |
| All OK | Case 1 | P0400 | OK (1) | — (1) | OK (2) | — (2) |
| NG exists | Case 3 | (1st trip) DTC | 1st trip DTC | — | 1st trip DTC | DTC (= MIL “ON”) |
| NG exists | Case 3 | SRT of EGR | “INCMP” | “INCMP” | “INCMP” | “CMPLT” |

OK: Self-diagnosis is carried out and the result is OK. NG: Self-diagnosis is carried out and the result is NG. —: Self-diagnosis is not carried out.

# [EC-54] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing (continued) — 2007 350Z service manual, Engine Control System

When all SRT related self-diagnoses showed OK results in a single cycle (Ignition OFF-ON-OFF), the SRT will indicate “CMPLT”. → Case 1 above When all SRT related self-diagnoses showed OK results through several different cycles, the SRT will indicate “CMPLT” at the time the respective self-diagnoses have at least one OK result. → Case 2 above If one or more SRT related self-diagnoses showed NG results in 2 consecutive cycles, the SRT will also indicate “CMPLT”. → Case 3 above The table above shows that the minimum number of cycles for setting SRT as “INCMP” is one (1) for each self-diagnosis (Case 1 & 2) or two (2) for one of self-diagnoses (Case 3). However, in preparation for the state emissions inspection, it is unnecessary for each self-diagnosis to be executed twice (Case 3) for the following reasons:
• The SRT will indicate “CMPLT” at the time the respective self-diagnoses have one (1) OK result.
• The emissions inspection requires “CMPLT” of the SRT only with OK self-diagnosis results.

# [EC-55] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Set Timing (continued) — 2007 350Z service manual, Engine Control System

• When, during SRT driving pattern, 1st trip DTC (NG) is detected prior to “CMPLT” of SRT, the self-diagnosis memory must be erased from ECM after repair.
• If the 1st trip DTC is erased, all the SRT will indicate “INCMP”.
    **NOTE:**
    SRT can be set as “CMPLT” together with the DTC(s). Therefore, DTC check must always be carried out prior to the state emission inspection even though the SRT indicates “CMPLT”.

# [EC-56] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure — 2007 350Z service manual, Engine Control System

If a vehicle has failed the state emissions inspection due to one or more SRT items indicating “INCMP”, review the flowchart diagnostic sequence on the next page.
[Figure PBIB2320E. Text in the figure: Vehicle rejected by IM; Start; Check for DTC's; DTC; Refer to “How to read DTC and 1st trip DTC”. *1; Repair malfunction(s) and erase DTC.; No DTC; Check SRT status; Refer to “How to display SRT status”. *2; AIl “CMPLT”; Any “INCMP”; Perform road test; Refer to "How to set SRT code". *3; Recheck for DTC's; Any; Make sure of all SRT “CMPLT”.; “INCMP”; Call TECH LINE or take appropriate action.; End.]
  *1 EC-52    *2 EC-56    *3 EC-57

# [EC-56] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › How to Display SRT Status — 2007 350Z service manual, Engine Control System

**WITH CONSULT-III**
Selecting “SRT STATUS” in “DTC & SRT CONFIRMATION” mode with CONSULT-III. For items whose SRT codes are set, a “CMPLT” is displayed on the CONSULT-III screen; for items whose SRT codes are not set, “INCMP” is displayed. A sample of CONSULT-III display for SRT code is shown in the figure. “INCMP” means the self-diagnosis is incomplete and SRT is not set. “CMPLT” means the self-diagnosis is complete and SRT is set.
**NOTE:**
Though displayed on the CONSULT-III screen, “HO2S HTR” is not SRT item.

# [EC-57] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › How to Display SRT Status (continued) — 2007 350Z service manual, Engine Control System

**WITH GST**
Selecting Service $01 with GST (Generic Scan Tool)
    **NO TOOLS**
A SRT code itself can not be displayed while only SRT status can be.
1. Turn ignition switch ON and wait 20 seconds.
2. SRT status is indicated as shown below.
– When all SRT codes are set, MIL lights up continuously.
– When any SRT codes are not set, MIL will flash periodically for 10 seconds.
[Figure PBIB2317E. Text in the figure: Engine is not running.; Ignition; ON; switch; OFF; Lighting; up; All SRT codes; MIL; are set.; Going; MIL starts; off; flashing.; Any SRT codes; are not set.; Time; 20 sec.; 10 sec..]

# [EC-57] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › How to Set SRT Code — 2007 350Z service manual, Engine Control System

To set all SRT codes, self-diagnosis for the items indicated above must be performed one or more times. Each diagnosis may require a long period of actual driving under various conditions.
    **WITH CONSULT-III**
Perform corresponding DTC Confirmation Procedure one by one based on Performance Priority in the table on EC-53, "SRT Item" .
    **WITHOUT CONSULT-III**
The most efficient driving pattern in which SRT codes can be properly set is explained on the next page. The driving pattern should be performed one or more times to set all SRT codes.

# [EC-58] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › Driving Pattern — 2007 350Z service manual, Engine Control System

[Figure PBIB2906E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Engine; stop; (minutes); Pattern 4; Note: Always drive vehicle in safe manner according to traffic conditions and obey all traffic laws.; Pattern 3; Refer to next page for more information and explanation of chart.; Zone B; Zone A; Pattern 2; Engine coolant temperature; becomes 70°C (158°F).; Pattern 1; EVAP control system; purge flow monitoring; Self-diagnostic test; Three way catalyst; Keep idling; below 50°C (122°F).; Heated oxygen; A/F sensor 1; sensor 2; Engine start; function; item; (53 - 60 MPH); (30 - 35 MPH); (0 MPH); Driving pattern; 86 - 96 km/h; 50 - 55 km/h; 0 km/h; (CONSULT-II; EVAP SYSTEM; screen term); CATALYST; SRT item; HO2S.]

# [EC-59] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › Driving Pattern (continued) — 2007 350Z service manual, Engine Control System

• The time required for each diagnosis varies with road surface conditions, weather, altitude, individual driving habits, etc. Zone A refers to the range where the time, required for the diagnosis under normal conditions*, is the shortest. Zone B refers to the range where the diagnosis can still be performed if the diagnosis is not completed within zone A.
*: Normal conditions refer to the following:
• Sea level
• Flat road
• Ambient air temperature: 20 - 30°C (68 - 86°F)
• Diagnosis is performed as quickly as possible under normal conditions. Under different conditions [For example: ambient air temperature other than 20 - 30°C (68 - 86°F)], diagnosis may also be performed.
Pattern 1:
• The engine is started at the engine coolant temperature of −10 to 35°C (14 to 95°F) (where the voltage between the ECM terminal 71 and ground is 3.0 - 4.3V).

# [EC-59] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › Driving Pattern (continued) — 2007 350Z service manual, Engine Control System

• The engine must be operated at idle speed until the engine coolant temperature is greater than 70°C (158°F) (where the voltage between the ECM terminal 71 and ground is lower than 1.4V).
• The engine is started at the fuel tank temperature of warmer than 0°C (32°F) (where the voltage between the ECM terminal 106 and ground is less than 4.1V).
Pattern 2:
• When steady-state driving is performed again even after it is interrupted, each diagnosis can be conducted. In this case, the time required for diagnosis may be extended.
Pattern 3:
• Operate vehicle following the driving pattern shown in the figure.
[Figure PBIB2244E. Text in the figure: (53 - 60 MPH); 86 - 96 km/h; 0 km/h; (0 MPH); 30 S; 1 MIN.]
• Release the accelerator pedal during decelerating vehicle speed from 90 km/h (56 MPH) to 0 km/h (0 MPH).
Pattern 4:
• The accelerator pedal must be held very steady during steady-state driving.

# [EC-59] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › Driving Pattern (continued) — 2007 350Z service manual, Engine Control System

• If the accelerator pedal is moved, the test must be conducted all over again.
*1: Depress the accelerator pedal until vehicle speed is 90 km/h (56 MPH), then release the accelerator pedal and keep it released for more than 10 seconds. Depress the accelerator pedal until vehicle speed is 90 km/h (56 MPH) again. *2: Checking the vehicle speed with GST is advised.
**Suggested Transmission Gear Position for A/T Models**
Set the selector lever in the D position.
**Suggested Upshift Speeds for M/T Models**
Shown below are suggested vehicle speeds for shifting into a higher gear. These suggestions relate to fuel economy and vehicle performance. Actual upshift speeds will vary according to road conditions, the weather and individual driving habits.

# [EC-59] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Emission-related Diagnostic Information › SRT Service Procedure › Driving Pattern (continued) — 2007 350Z service manual, Engine Control System

|  | For normal acceleration in low altitude areas [less than 1,219 m (4,000 ft)]: |  | For quick acceleration in low altitude areas and high altitude areas [over 1,219 m (4,000 ft)]: |
|---|---|---|---|
| Gear change | ACCEL shift point km/h (MPH) | CRUISE shift point km/h (MPH) | km/h (MPH) |
| 1st to 2nd | 21 (13) | 13 (8) | 24 (15) |
| 2nd to 3rd | 37 (23) | 26 (16) | 40 (25) |
| 3rd to 4th | 48 (30) | 40 (25) | 64 (40) |
| 4th to 5th | 60 (37) | 45 (28) | 72 (45) |
| 6th | 68 (42) | 53 (33) | 80 (50) |

**Suggested Maximum Speed in Each Gear**
