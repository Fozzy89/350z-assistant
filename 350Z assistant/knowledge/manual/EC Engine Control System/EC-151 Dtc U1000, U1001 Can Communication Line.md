# [EC-151 to EC-153] DTC U1000, U1001 CAN COMMUNICATION LINE — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-151 to EC-153 (EC.pdf pages 151–153), parts group 23710, Revision: 2006 November.

In this file: Description (EC-151); On Board Diagnosis Logic (EC-151); DTC Confirmation Procedure (EC-151); Wiring Diagram (EC-152); Diagnostic Procedure (EC-153).

# [EC-151] DTC U1000, U1001 CAN COMMUNICATION LINE › Description — 2007 350Z service manual, Engine Control System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only.

# [EC-151] DTC U1000, U1001 CAN COMMUNICATION LINE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| U1000*¹ 1000*¹ | CAN communication line | • When ECM is not transmitting or receiving CAN communication signal of OBD (emission-related diagnosis) for 2 seconds or more. | • Harness or connectors (CAN communication line is open or shorted) |
| U1001*² 1001*² | CAN communication line | • When ECM is not transmitting or receiving CAN communication signal other than OBD (emission-related diagnosis) for 2 seconds or more. | • Harness or connectors (CAN communication line is open or shorted) |

***1: This self-diagnosis has the one trip detection logic. *2: The MIL will not light up for this self-diagnosis.**

# [EC-151] DTC U1000, U1001 CAN COMMUNICATION LINE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and wait at least 3 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-153, "Diagnostic Procedure" .

# [EC-152] DTC U1000, U1001 CAN COMMUNICATION LINE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1616E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-CAN-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; :DATA LINE; TO LAN-CAN; 114; 113; CAN-H; CAN-L; ECM; M71; 97101105109113117; 121; 125; 98 102 106 110 114 118; 122; 126; 99; 103107111115; 119; 123; 127; H.S.; 100104108112116120; 124; 128; GY.]

# [EC-153] DTC U1000, U1001 CAN COMMUNICATION LINE › Diagnostic Procedure — 2007 350Z service manual, Engine Control System

Go to LAN-48, "CAN System Specification Chart" .
