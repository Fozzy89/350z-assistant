# [GI-36 to GI-38] CONSULT-III/GST CHECKING SYSTEM — 2007 350Z service manual, General Information — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section GI (General Information), GI-36 to GI-38 (GI.pdf pages 36–38), parts group 00000, Revision: 2006 November.

In this file: Description (GI-36); Function and System Application (GI-36); CONSULT-III Data Link Connector (DLC) Circuit (GI-37).

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Description — 2007 350Z service manual, General Information

• When CONSULT-III/GST is connected with a data link connector (A) equipped on the vehicle side, it will communicate with the control unit equipped in the vehicle and then enable various kinds of diagnostic tests.
[Figure SAIA1557E.]
        **1 : Instrument driver lower panel**
• Refer to CONSULT-III operation manual for more information.

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Function and System Application — 2007 350Z service manual, General Information

| Diagnostic test mode | Function | ENGINE | A/T | ABS (Including TCS) | ABS (Including VDC) | AIR BAG | BCM | METER A/C AMP | NATS(NVIS) * | AIR PRESSURE MONITOR | IPDM E/R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Work support | This mode enables a technician to adjust some devices faster and more accurately by following the indications on CONSULT- II. | x | - | - | x | - | x | - | - | x | - |
| Self-diagnostic results | Self-diagnostic results can be read and erased quickly. | x | x | x | x | x | x | x | x | x | x |
| Trouble diagnostic record | Current self-diagnostic results and all trouble diagnostic records previously stored can be read. | - | - | - | - | x | - | - | - | - | - |

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Function and System Application (continued) — 2007 350Z service manual, General Information

(table continued)

| Diagnostic test mode | Function | ENGINE | A/T | ABS (Including TCS) | ABS (Including VDC) | AIR BAG | BCM | METER A/C AMP | NATS(NVIS) * | AIR PRESSURE MONITOR | IPDM E/R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Data monitor | Input/Output data in the ECU can be read. | x | x | x | x | - | x | x | - | x | x |
| CAN diagnosis support monitor | The condition of CAN communication line can be read. | x | x | x | x | - | x | x | - | - | x |
| Active test | Diagnostic Test Mode in which CONSULT-II drives some actuators apart from the ECUs and also shifts some parameters in a specified range. | x | - | x | x | - | x | - | - | - | x |

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Function and System Application (continued) — 2007 350Z service manual, General Information

(table continued)

| Diagnostic test mode | Function | ENGINE | A/T | ABS (Including TCS) | ABS (Including VDC) | AIR BAG | BCM | METER A/C AMP | NATS(NVIS) * | AIR PRESSURE MONITOR | IPDM E/R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DTC & SRT confirmation | The results of SRT (System Readiness Test) and the self-diagnosis status/result can be confirmed. | x | - | - | - | - | - | - | - | - | - |
| DTC work support | This mode enables a technician to monitor the status/results of self-diagnosis performed by the ECU. | - | x | - | - | - | - | - | - | - | - |
| ECU (ECM/TCM) part number | ECU (ECM/TCM) part number can be read. | x | x | x | x | - | - | - | - | x | - |

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Function and System Application (continued) — 2007 350Z service manual, General Information

(table continued)

| Diagnostic test mode | Function | ENGINE | A/T | ABS (Including TCS) | ABS (Including VDC) | AIR BAG | BCM | METER A/C AMP | NATS(NVIS) * | AIR PRESSURE MONITOR | IPDM E/R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ECU discriminated No. | Classification number of a replacement ECU can be read to prevent an incorrect ECU from being installed. | - | - | - | - | x | - | - | - | - | - |
| Function test | This mode can show results of self-diagnosis of ECU with either ‘OK’ or ‘NG’. For engines, more practical tests regarding sensors/switches and/or actuators are available. | x | x | x | x | x | - | - | - | - | - |

# [GI-36] CONSULT-III/GST CHECKING SYSTEM › Function and System Application (continued) — 2007 350Z service manual, General Information

(table continued)

| Diagnostic test mode | Function | ENGINE | A/T | ABS (Including TCS) | ABS (Including VDC) | AIR BAG | BCM | METER A/C AMP | NATS(NVIS) * | AIR PRESSURE MONITOR | IPDM E/R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Control unit initialization | All registered ignition key IDs in NATS components can be initialized and new IDs can be registered. | - | - | - | - | - | - | - | x | - | - |

x: Applicable *: Nissan Anti-Theft System (Nissan Vehicle Immobilizer System)

# [GI-37] CONSULT-III/GST CHECKING SYSTEM › CONSULT-III Data Link Connector (DLC) Circuit › INSPECTION PROCEDURE — 2007 350Z service manual, General Information

If the CONSULT-III cannot diagnose the system properly, check the following items.

| Symptom | Check item |
|---|---|
| CONSULT-III cannot access any system. | • CONSULT-III DLC power supply circuit (Terminal 8) and ground circuit (Terminal 4) |
| CONSULT-III cannot access individual system. (Other systems can be accessed.) | • Power supply and ground circuit for the control unit of the system (For detailed circuit, refer to wiring diagram for each system.) • Open or short circuit between the system and CONSULT-III DLC (For detailed circuit, refer to wiring diagram for each system.) • Open or short circuit CAN communication line. Refer to LAN-16, "Trouble Diagnosis Flow Chart" . |

**NOTE:**
The DDL1 and DDL2 circuits from DLC pins 12, 13, 14 and 15 may be connected to more than one system. A short in a DDL circuit connected to a control unit in one system may affect CONSULT-III access to other systems.

# [GI-38] CONSULT-III/GST CHECKING SYSTEM › CONSULT-III Data Link Connector (DLC) Circuit › CIRCUIT DIAGRAM — 2007 350Z service manual, General Information

[Wiring diagram TAWT0053E. Text read from the wiring diagram (labels only, connections are in the drawing): CAN communication line for diagnosis; (BODY CONTROL; 40; DDL2 communication line; ENT; UTION; ENGINE ROOM); MODULE); BCM; : Without VDC system; E/R; (INTELLIGE; POWER; 39; : With VDC system; IPDM E; : With A/T; UNIFIED METER; 49; AND A/C AMP.; ΛM; 48; 46; DIAGNOSIS; AIR BAG; SENSOR; UNI; CONTROL UNIT); ABS ACTUATOR; ELECTRIC; AND; OV; CONNECTOR; VDC/TCS/ABS; DATA LINK; CONTROL; (TRANSMISSION; FUSE; A/T ASSEMBLY; BATTERY; 14; TCM; IGNIIOS SOTITCH; ON or START; 113;
[Wiring diagram TAWT0053E, text continued: ECM.]
