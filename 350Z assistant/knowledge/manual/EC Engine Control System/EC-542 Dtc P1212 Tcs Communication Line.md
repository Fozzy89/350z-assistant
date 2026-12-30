# [EC-542] DTC P1212 TCS COMMUNICATION LINE — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-542 (EC.pdf page 542), parts group 47850, Revision: 2006 November.

In this file: Description (EC-542); On Board Diagnosis Logic (EC-542); DTC Confirmation Procedure (EC-542); Diagnostic Procedure (EC-542).

# [EC-542] DTC P1212 TCS COMMUNICATION LINE › Description — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P1212 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC P1212 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
This CAN communication line is used to control the smooth engine operation during the TCS operation. Pulse signals are exchanged between ECM and VDC/TCS/ABS control unit (with VDC models) or “ABS actuator and electric unit (control unit)” (without VDC models).
**Be sure to erase the malfunction information such as DTC not only for VDC/TCS/ABS control unit (with VDC models) or “ABS actuator and electric unit (control unit)” (without VDC models) but also for ECM after TCS related repair.**

# [EC-542] DTC P1212 TCS COMMUNICATION LINE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

• Freeze frame data is not stored in the ECM for this self-diagnosis.
• The MIL will not light up for this self-diagnosis.

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1212 1212 | TCS communication line | ECM can not receive the information from VDC/TCS/ABS control unit (with VDC models) or “ABS actuator and electric unit (control unit)” (without VDC models) continuously. | • Harness or connectors (The CAN communication line is open or shorted.) • VDC/TCS/ABS control unit (with VDC models) • ABS actuator and electric unit (control unit) (without VDC models) • Dead (Weak) battery |

# [EC-542] DTC P1212 TCS COMMUNICATION LINE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 10.5V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for at least 10 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-542, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-542] DTC P1212 TCS COMMUNICATION LINE › Diagnostic Procedure — 2007 350Z service manual, Engine Control System

Go to BRC-82, "TROUBLE DIAGNOSIS"  (With VDC models) or BRC-42, "TROUBLE DIAGNOSIS"  (Without VDC models).
