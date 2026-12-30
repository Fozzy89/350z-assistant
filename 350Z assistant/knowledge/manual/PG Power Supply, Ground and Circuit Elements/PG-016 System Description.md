# [PG-16] System Description — 2007 350Z service manual, Power Supply, Ground and Circuit Elements — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section PG (Power Supply, Ground and Circuit Elements), PG-16 (PG.pdf page 16), parts group 284B7, Revision: 2006 November.

# [PG-16] System Description — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

• IPDM E/R (Intelligent Power Distribution Module Engine Room) integrates relays and fuse blocks which were originally placed in engine room. It controls integrated relays via IPDM E/R control circuit.
• IPDM E/R integrated control unit performs ON-OFF operation of relay, hood switch signal reception, etc.
• It controls operation of each electrical part via ECM, BCM and CAN communication lines.
**CAUTION:**
**None of the IPDM E/R-integrated relays can be removed.**

# [PG-16] System Description › SYSTEMS CONTROLLED BY IPDM E/R — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

IPDM E/R receives a request signal from each control unit with CAN communication. It controls each system.

| Control system | Transmit control unit | Control part |
|---|---|---|
| Lamp control | BCM | • Head lamps (HI, LO) • Parking lamps, license plate lamps and tail lamps |
| Wiper control | BCM | Front wipers |
| Rear window defogger control | BCM | Rear window defogger |
| A/C compressor control | ECM | A/C compressor (magnet clutch) |
| Cooling fan control | ECM | Cooling fan |

# [PG-16] System Description › CAN COMMUNICATION LINE CONTROL — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

With CAN communication, by connecting each control unit using two communication lines (CAN L line, CAN H line), it is possible to transmit maximum amount of information with minimum wiring. Each control unit can transmit and receive data, and reads necessary information only.
1. Fail-safe control
    • When CAN communication with other control units is impossible, IPDM E/R performs fail-safe control. After CAN communication recovers normally, it also returns to normal control.
    • Operation of control parts by IPDM E/R during fail-safe mode is as follows:

# [PG-16] System Description › CAN COMMUNICATION LINE CONTROL (continued) — 2007 350Z service manual, Power Supply, Ground and Circuit Elements

| Controlled system | Fail-safe mode |
|---|---|
| Headlamp | • With the ignition switch ON, the headlamp (low) is ON. • With the ignition switch OFF, the headlamp (low) is OFF. |
| Parking, license plate and tail lamps | • With the ignition switch ON, the parking, license plate and tail lamps are ON. • With the ignition switch OFF, the parking, license plate and tail lamps are OFF. |
| Cooling fan | • With the ignition switch ON, the cooling fan HI operates. • With the ignition switch OFF, the cooling fan stops. |
| Front wiper | Until the ignition switch is turned OFF, the front wiper LO and HI remains in the same status it was in just before fail−safe control was initiated. |
| Rear window defogger | Rear window defogger relay OFF |
| A/C compressor | A/C compressor OFF |
