# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-627 (EC.pdf page 627), parts group 31935, Revision: 2006 November.

In this file: Description (EC-627); CONSULT-III Reference Value in Data Monitor Mode (EC-627); On Board Diagnosis Logic (EC-627); Diagnostic Procedure (EC-627).

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › Description — 2007 350Z service manual, Engine Control System

ECM receives turbine revolution sensor signal from TCM through CAN communication line. ECM uses this signal for engine control.

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| I/P PULLY SPD | • Vehicle speed: More than 20 km/h (12 MPH) | Almost the same speed as the tachometer indication |

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P1715 is displayed with DTC U1000, U1001 first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC P1715 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
• If DTC P1715 is displayed with DTC P0605, first perform the trouble diagnosis for DTC P0605. Refer to EC-512, "DTC P0605 ECM" .
• If DTC P1715 is displayed with DTC P0335, first perform the trouble diagnosis for DTC P0335. Refer to EC-386, "DTC P0335 CKP SENSOR (POS)" .
• If DTC P1715 is displayed with DTC P0340 or P0345 first perform the trouble diagnosis for DTC P0340 or P0345. Refer to EC-394, "DTC P0340, P0345 CMP SENSOR (PHASE)" .
**The MIL will not light up for this self-diagnosis.**

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1715 1715 | Input speed sensor (Turbine revolution sensor) (TCM output) | Turbine revolution sensor signal is different from the theoretical value calculated by ECM from revolution sensor signal and engine rpm signal. | • Harness or connectors (The CAN communication line is open or shorted) • Harness or connectors (Turbine revolution sensor circuit is open or shorted) • TCM |

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › Diagnostic Procedure › 1. CHECK DTC WITH TCM — 2007 350Z service manual, Engine Control System

Check DTC with TCM. Refer to AT-37, "ON BOARD DIAGNOSTIC (OBD) SYSTEM" . OK or NG
  OK    >> GO TO 2.
  NG    >> Perform trouble shooting relevant to DTC indicated.

# [EC-627] DTC P1715 INPUT SPEED SENSOR (TURBINE REVOLUTION SENSOR) › Diagnostic Procedure › 2. REPLACE TCM — 2007 350Z service manual, Engine Control System

Replace TCM. Refer to AT-40, "TROUBLE DIAGNOSIS" .
        **>> INSPECTION END**
