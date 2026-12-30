# [LAN-4 to LAN-7] SYSTEM DESCRIPTION — 2007 350Z service manual, LAN System (CAN communication) — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LAN (LAN System (CAN communication)), LAN-4 to LAN-7 (LAN.pdf pages 4–7), parts group 00000, Revision: 2006 November.

In this file: CAN Communication System (LAN-4); Diag on CAN (LAN-6).

# [LAN-4] SYSTEM DESCRIPTION › CAN Communication System — 2007 350Z service manual, LAN System (CAN communication)

• CAN communication is a multiplex communication system. This enables the system to transmit and receive large quantities of data at high speed by connecting control units with two communication lines (CAN-H and CAN-L).
• Control units on the CAN network transmit signals using the CAN communication control circuit. They receive only necessary signals from other control units to operate various functions.
• CAN communication lines adopt twisted-pair line style (two lines twisted) for noise immunity.

# [LAN-4] SYSTEM DESCRIPTION › CAN Communication System › SYSTEM DIAGRAM — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8887E. Text in the figure: Main line; Splice; CAN-H; CAN-L; Branch line; Control unit; Termination circuit.]
Each control unit passes an electric current to the termination circuits when transmitting CAN communication signal. The termination circuits produce an electrical potential difference between CAN-H and CAN-L. CAN communication system transmits and receives CAN communication signals by the potential difference.

| Component | Description |
|---|---|
| Main line | CAN communication line between splices |
| Branch line | CAN communication line between splice and a control unit |
| Splice | A point connecting a branch line with a main line |
| Termination circuit | Refer to LAN-5, "CAN COMMUNICATION CONTROL CIRCUIT" . |

# [LAN-5] SYSTEM DESCRIPTION [CAN FUNDAMENTAL] › CAN Communication System › CAN COMMUNICATION CONTROL CIRCUIT — 2007 350Z service manual, LAN System (CAN communication)

[Figure SKIB8713E. Text in the figure: Inside of control unit; Connector; Tx; CAN-H; CAN controller; Transceiver IC; Noise filter; Termination; Terminals; circuit; CAN-L; Rx.]

| Component | System description |
|---|---|
| CAN controller | It controls CAN communication signal transmission and reception, error detection, etc. |
| Transceiver IC | It converts digital signal into CAN communication signal, and CAN communication signal into digital signal. |
| Noise filter | It eliminates noise of CAN communication signal. |
| Termination circuit* (Resistance of approx. 120 Ω) | It produces potential difference. |

*: These are the only control units wired with both ends of CAN communication system.

# [LAN-6] SYSTEM DESCRIPTION [CAN FUNDAMENTAL] › Diag on CAN › DESCRIPTION — 2007 350Z service manual, LAN System (CAN communication)

“Diag on CAN” is a diagnosis using CAN communication instead of previous DDL1 and DDL2 communication line, between control unit and diagnosis unit.
**SYSTEM DIAGRAM**
[Figure SKIB8714E. Text in the figure: - :DDL1 communication line (Tx, Rx); :DDL2 communication line (K-LINE); :CAN communication line (CAN-H,CAN-L); Unit with DDL1 communication line (Tx, Rx) (for trouble diagnosis); Data link connector; 161514131211109; 87654321; Diag on CAN; unit; Unit with DDL2 communication line (K-LINE) (for trouble diagnosis).]

| Name | Harness | Description |
|---|---|---|
| DDL1 | Tx Rx | It is used for trouble diagnosis. (CAN-H and CAN-L are used for controlling) |
| DDL2 | K-LINE | It is used for trouble diagnosis. (CAN-H and CAN-L are used for controlling) |
| Diag on CAN | CAN-H CAN-L | It is used for trouble diagnosis and control. |
