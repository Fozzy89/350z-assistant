# [LAN-73 to LAN-76] TROUBLE DIAGNOSIS — IPDM E/R Branch Line Circuit — 2007 350Z service manual, LAN System (CAN communication) — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LAN (LAN System (CAN communication)), LAN-73 to LAN-76 (LAN.pdf pages 73–76), parts group 00004, Revision: 2006 November. Part 4 of 4 of the topic “TROUBLE DIAGNOSIS”.

In this file: IPDM E/R Branch Line Circuit (LAN-73); CAN Communication Circuit (LAN-74).

# [LAN-73] TROUBLE DIAGNOSIS [CAN] › IPDM E/R Branch Line Circuit — 2007 350Z service manual, LAN System (CAN communication)

INSPECTION PROCEDURE

# [LAN-73] TROUBLE DIAGNOSIS [CAN] › IPDM E/R Branch Line Circuit › 1. CHECK CONNECTOR — 2007 350Z service manual, LAN System (CAN communication)

1. Turn the ignition switch OFF.
2. Disconnect the battery cable from the negative terminal.
3. Check the following terminals and connectors for damage, bend and loose connection (unit side and connector side).
– IPDM E/R connector
– Harness connector E108 (Models with VDC)
– Harness connector M15 (Models with VDC)
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair the terminal and connector.

# [LAN-73] TROUBLE DIAGNOSIS [CAN] › IPDM E/R Branch Line Circuit › 2. CHECK HARNESS FOR OPEN CIRCUIT — 2007 350Z service manual, LAN System (CAN communication)

1. Disconnect the connector of IPDM E/R.
2. Check the resistance between the IPDM E/R harness connector terminals.

| IPDM E/R harness connector |  |  | Resistance (Ω) |
|---|---|---|---|
| Connector No. | Terminal No. | Terminal No. | Resistance (Ω) |
| E9 | 48 | 49 | Approx. 108 – 132 |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair the IPDM E/R branch line.

# [LAN-74] TROUBLE DIAGNOSIS [CAN] › IPDM E/R Branch Line Circuit › 3. CHECK POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, LAN System (CAN communication)

Check the power supply and the ground circuit of the IPDM E/R. Refer to PG-24, "IPDM E/R Power/Ground Circuit Inspection"  . OK or NG
  OK    >> • Present error: Replace the IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R"
          .
          • Past error: Error was detected in the IPDM E/R branch line.
  NG    >> Repair the power supply and the ground circuit.

# [LAN-74] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit — 2007 350Z service manual, LAN System (CAN communication)

INSPECTION PROCEDURE

# [LAN-74] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 1. CONNECTOR INSPECTION — 2007 350Z service manual, LAN System (CAN communication)

1. Turn the ignition switch OFF.
2. Disconnect the battery cable from the negative terminal.
3. Disconnect all the unit connectors on CAN communication system.
4. Check terminals and connectors for damage, bend and loose connection.
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair the terminal and connector.

# [LAN-74] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 2. CHECK HARNESS CONTINUITY (SHORT CIRCUIT) — 2007 350Z service manual, LAN System (CAN communication)

Check the continuity between the data link connector terminals.

| Data link connector |  |  | Continuity |
|---|---|---|---|
| Connector No. | Terminal No. | Terminal No. | Continuity |
| M8 | 6 | 14 | No |

OK or NG
  OK    >> GO TO 3.
  NG    >> Check the harness and repair the root cause.

# [LAN-74] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 3. CHECK HARNESS CONTINUITY (SHORT CIRCUIT) — 2007 350Z service manual, LAN System (CAN communication)

Check the continuity between the data link connector and the ground.

| Data link connector |  | Ground | Continuity |
|---|---|---|---|
| Connector No. | Terminal No. | Ground | Continuity |
| M8 | 6 | Ground | No |
| M8 | 14 | Ground | No |

OK or NG
  OK    >> GO TO 4.
  NG    >> Check the harness and repair the root cause.

# [LAN-75] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 4. CHECK ECM AND IPDM E/R TERMINATION CIRCUIT — 2007 350Z service manual, LAN System (CAN communication)

1. Remove the ECM and the IPDM E/R.
2. Check the resistance between the ECM terminals.
[Figure LKIA0037E. Text in the figure: ECM and IPDM E/R.]

| ECM |  | Resistance (Ω) |
|---|---|---|
| Terminal No. |  | Resistance (Ω) |
| 114 | 113 | Approx. 108 – 132 |

3. Check the resistance between the IPDM E/R terminals.

| IPDM E/R |  | Resistance (Ω) |
|---|---|---|
| Terminal No. |  | Resistance (Ω) |
| 48 | 49 | Approx. 108 – 132 |

OK or NG
  OK    >> GO TO 5.
  NG    >> Replace the ECM and/or the IPDM E/R.

# [LAN-75] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 5. CHECK SYMPTOM — 2007 350Z service manual, LAN System (CAN communication)

Connect all the connectors. Check if the symptoms described in the “Symptom (Results from interview with customer)” are reproduced. Inspection result
  Reproduced>>GO TO 6. Non-reproduced>>Start the diagnosis again. Follow the trouble diagnosis procedure when past error is
          detected.

# [LAN-75] TROUBLE DIAGNOSIS [CAN] › CAN Communication Circuit › 6. CHECK UNIT REPRODUCTION — 2007 350Z service manual, LAN System (CAN communication)

Perform the reproduction test as per the following procedure for each unit.
1. Turn the ignition switch OFF.
2. Disconnect the battery cable from the negative terminal.
3. Disconnect one of the unit connectors of CAN communication system.
    **NOTE:**
    ECM and IPDM E/R have a termination circuit. Check other units first.
4. Connect the battery cable to the negative terminal. Check if the symptoms described in the “Symptom (Results from interview with customer)” are reproduced.
    **NOTE:**
    Although unit-related error symptoms occur, do not confuse them with other symptoms.
Inspection result
  Reproduced>>Connect the connector. Check other units as per the above procedure. Non-reproduced>>Replace the unit whose connector was disconnected.
