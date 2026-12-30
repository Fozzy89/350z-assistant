# [EC-154 to EC-155] DTC U1010 CAN COMMUNICATION — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-154 to EC-155 (EC.pdf pages 154–155), parts group 23710, Revision: 2006 November.

In this file: Description (EC-154); On Board Diagnosis Logic (EC-154); DTC Confirmation Procedure (EC-154); Diagnostic Procedure (EC-155).

# [EC-154] DTC U1010 CAN COMMUNICATION › Description — 2007 350Z service manual, Engine Control System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [EC-154] DTC U1010 CAN COMMUNICATION › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

• This self-diagnosis has one trip detection logic (A/T models).
• The MIL will not light up for this self-diagnosis (M/T models).

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| U1010 1010 | CAN communication bus | When detecting error during the initial diagnosis of CAN controller of ECM. | • ECM |

# [EC-154] DTC U1010 CAN COMMUNICATION › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check DTC.
3. If DTC is detected, go to EC-155, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-155] DTC U1010 CAN COMMUNICATION › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELF-DIAG RESULTS” mode with CONSULT-III.
3. Touch “ERASE”.
4. Perform DTC Confirmation Procedure.
    See EC-154, "DTC Confirmation Procedure" .
5. Is the DTC U1010 displayed again?
    **With GST**
1. Turn ignition switch ON.
2. Select Service $04 with GST.
3. Perform DTC Confirmation Procedure.
    See EC-154, "DTC Confirmation Procedure" .
4. Is the DTC U1010 displayed again?
Yes or No
  Yes    >> GO TO 2.
  **No    >> INSPECTION END**

# [EC-155] DTC U1010 CAN COMMUNICATION › Diagnostic Procedure › 2. REPLACE ECM — 2007 350Z service manual, Engine Control System

1. Replace ECM.
2. Perform initialization of NVIS (NATS) system and registration of all NVIS (NATS) ignition key IDs. Refer to BL-152, "ECM Re-communicating Function" .
3. Perform EC-76, "VIN Registration" .
4. Perform EC-76, "Exhaust Valve Timing Control Learning"
5. Perform EC-77, "Accelerator Pedal Released Position Learning" .
6. Perform EC-77, "Throttle Valve Closed Position Learning" .
7. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
