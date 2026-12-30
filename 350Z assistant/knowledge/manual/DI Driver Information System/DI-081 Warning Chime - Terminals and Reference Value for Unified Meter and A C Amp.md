# [DI-81 to DI-87] WARNING CHIME — Terminals and Reference Value for Unified Meter and A/C Amp. — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-81 to DI-87 (DI.pdf pages 81–87), parts group 24814, Revision: 2006 November. Part 2 of 3 of the topic “WARNING CHIME”.

In this file: Terminals and Reference Value for Unified Meter and A/C Amp. (DI-81); Terminals and Reference Value for Combination Meter (DI-81); CONSULT-III Function (METER A/C AMP) (DI-83); CONSULT-III Function (BCM) (DI-83); Trouble Diagnosis (DI-83); Symptom Chart (DI-84); Power Supply and Ground Circuit Inspection (DI-84); Meter Buzzer Circuit Inspection (DI-85); Driver Side Door Switch Signal Inspection (DI-86).

# [DI-81] WARNING CHIME › Terminals and Reference Value for Unified Meter and A/C Amp. — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Item | Measuring condition |  | Reference value (Approx.) |
|---|---|---|---|---|---|
| Terminal No. | Wire color | Item | Ignition switch | Operation or condition | Reference value (Approx.) |
| 1 | L | CAN-H | OFF | — | — |
| 9 | L/OR | TX communication line (To combination meter) | ON | — | [Figure SKIA3362E] |
| 11 | P | CAN-L | OFF | — | — |
| 19 | R/G | RX communication line (From combination meter) | ON | — | [Figure SKIA3361E] |
| 21 | R/W | Battery power supply | OFF | — | Battery voltage |
| 22 | Y/G | Ignition power supply | ON | — | Battery voltage |
| 29 | B | Ground (POWER) | ON | — | 0 V |
| 30 | B | Ground | ON | — | 0 V |

[Figure SKIA3362E. Text in the figure: (V); 6420; 1ms.]

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-81] WARNING CHIME › Terminals and Reference Value for Unified Meter and A/C Amp. (continued) — 2007 350Z service manual, Driver Information System

[Figure SKIA3361E. Text in the figure: (V); 6420; mm; 1ms.]

# [DI-81] WARNING CHIME › Terminals and Reference Value for Combination Meter — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Item | Measuring condition |  | Reference value (Approx.) |
|---|---|---|---|---|---|
| Terminal No. | Wire color | Item | Ignition switch | Operation or condition | Reference value (Approx.) |
| 1 | BR/Y | Seat belt buckle switch (Driver side) | ON | Seat belt is unfastened. | 0 V |
| 1 | BR/Y | Seat belt buckle switch (Driver side) | ON | Seat belt is fastened. | 5 V |

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-82] WARNING CHIME › Terminals and Reference Value for Combination Meter (continued) — 2007 350Z service manual, Driver Information System

| Terminal No. | Wire color | Item | Measuring condition |  | Reference value (Approx.) |
|---|---|---|---|---|---|
| Terminal No. | Wire color | Item | Ignition switch | Operation or condition | Reference value (Approx.) |
| 10 | B | Ground | ON | — | 0 V |
| 11 | B | Ground | ON | — | 0 V |
| 12 | B | Ground | ON | — | 0 V |
| 21 | R/G | TX communication line (To unified meter and A/C amp.) | ON | — | [Figure SKIA3361E] |
| 22 | L/OR | RX communication line (From unified meter and A/C amp.) | ON | — | [Figure SKIA3362E] |
| 23 | G/Y | Ignition power supply | ON | — | Battery voltage |
| 24 | R/W | Battery power supply | OFF | — | Battery voltage |

[Figure SKIA3361E. Text in the figure: (V); 6420; mm; 1ms.]

# [DI-82] WARNING CHIME › Terminals and Reference Value for Combination Meter (continued) — 2007 350Z service manual, Driver Information System

[Figure SKIA3362E. Text in the figure: (V); 6420; 1ms.]

# [DI-83] WARNING CHIME › CONSULT-III Function (METER A/C AMP) — 2007 350Z service manual, Driver Information System

Refer to DI-47, "CONSULT-III Function (METER A/C AMP)"  in “UNIFIED METER AND A/C AMP”.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-83] WARNING CHIME › CONSULT-III Function (BCM) — 2007 350Z service manual, Driver Information System

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.
**DIAGNOSTIC ITEMS DESCRIPTION**

| System | Test item | Diagnosis mode | Description |
|---|---|---|---|
| BCM | BCM | SELF-DIAG RESULT | BCM performs self-diagnosis of CAN communication. |
| BCM | BUZZER | DATA MONITOR | The input data to the BCM control unit is displayed in real time. |
| BCM | BUZZER | ACTIVE TEST | Operation of electrical loads can be checked by sending driving signal to them. |

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-83] WARNING CHIME › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List — 2007 350Z service manual, Driver Information System

| Monitor item [Unit] | ALL SIGNALS | SELECTION FROM MENU | Contents |
|---|---|---|---|
| IGN ON SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of ignition switch. |
| KEY ON SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of key switch. |
| DOOR SW-DR [ON/OFF] | X | X | Indicates [ON/OFF] condition of driver side door switch. |
| LIGHT SW 1ST [ON/OFF] | X | X | Indicates [ON/OFF] condition of lighting switch. |
| BUCKLE SW [ON/OFF] | X | X | Indicates [ON/OFF] condition of seat belt switch. |

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-83] WARNING CHIME › CONSULT-III Function (BCM) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Driver Information System

| Test item | Malfunction is detected when··· |
|---|---|
| LIGHT WARN ALM | This test is able to check light warning chime operation. |
| IGN KEY WARN ALM | This test is able to check ignition key warning chime operation. |
| SEAT BELT WARN ALM | This test is able to check seat belt warning chime operation. |

**SELF-DIAGNOSTIC RESULTS**
**Display Item List**

| Display item [Code] | Malfunction is detected when··· |
|---|---|
| CAN communication [U1000] | Malfunction is detected in CAN communication. |

**NOTE:**
If “CAN communication [U1000]” is indicated, after printing the monitor item, go to “CAN system”. Refer to LAN-48, "CAN System Specification Chart" .

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-83] WARNING CHIME › Trouble Diagnosis › HOW TO PERFORM TROUBLE DIAGNOSIS — 2007 350Z service manual, Driver Information System

1. Confirm the symptom and customer complaint.
2. Understand the outline of system. Refer to DI-71, "System Description" .
3. Perform the preliminary inspection. Refer to DI-84, "PRELIMINARY INSPECTION" .
4. Referring to trouble diagnosis chart, make sure the cause of the malfunction and repair or replace applicable parts. Refer to DI-84, "Symptom Chart" .
5. Does warning chime system operate normally? If yes, GO TO 6. If no, GO TO 4.
6. INSPECTION END

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-84] WARNING CHIME › Trouble Diagnosis › PRELIMINARY INSPECTION › 1. CHECK BCM (CONSULT-III) — 2007 350Z service manual, Driver Information System

Perform self-diagnosis of BCM. Refer to BCS-15, "CONSULT-III Function (BCM)" . Self-diagnostic results
  No malfunction detected>> GO TO 2. Malfunction detected>> Check applicable parts, and repair or replace corresponding parts.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-84] WARNING CHIME › Trouble Diagnosis › PRELIMINARY INSPECTION › 2. CHECK UNIFIED METER AND A/C AMP.  (CONSULT-III) — 2007 350Z service manual, Driver Information System

Perform self-diagnosis of unified meter and A/C amp. Refer to DI-47, "CONSULT-III Function (METER A/C AMP)" . Self-diagnostic results
  No malfunction detected>> INSPECTION END Malfunction detected>> Check applicable parts, and repair or replace corresponding parts.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-84] WARNING CHIME › Symptom Chart — 2007 350Z service manual, Driver Information System

| Symptom | Diagnoses/Service procedure |
|---|---|
| All warning chimes do not activate. | Perform the following inspections. 1. DI-84, "Power Supply and Ground Circuit Inspection". 2. DI-85, "Meter Buzzer Circuit Inspection". Replace BCM, found normal function in the above inspections. |
| Ignition key warning chime does not activate. | Perform the following inspections. 1. DI-87, "Key Switch Signal Inspection". 2. DI-86, "Driver Side Door Switch Signal Inspection". Replace BCM, found normal function in the above inspection. |
| Light warning chime does not activate. | Perform the following inspections. 1. DI-88, "Lighting Switch Signal Inspection". 2. DI-86, "Driver Side Door Switch Signal Inspection". Replace BCM, found normal function in the above inspection. |

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-84] WARNING CHIME › Symptom Chart (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Symptom | Diagnoses/Service procedure |
|---|---|
| Seat belt warning chime does not activate. | Perform DI-88, "Seat Belt Buckle Switch (Driver Side) Signal Inspection" . Replace BCM, found normal function in the above inspection. |

# [DI-84] WARNING CHIME › Power Supply and Ground Circuit Inspection › 1. CHECK FUSE AND FUSIBLE LINK — 2007 350Z service manual, Driver Information System

Check for blown BCM fuse and fusible link.

| Unit | Power source | Fuse and fusible link No. |
|---|---|---|
| BCM | Battery | F |
| BCM | Battery | 18 |
| BCM | Ignition switch ON or START | 1 |

OK or NG
  OK    >> GO TO 2.
  NG    >> Be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-4, "POWER
          SUPPLY ROUTING CIRCUIT" .

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-85] WARNING CHIME › Power Supply and Ground Circuit Inspection › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Driver Information System

Check voltage between BCM harness connector and ground.
[Figure SKIB2802E. Text in the figure: H.S.; BCM connector.]

| Terminals |  |  | Ignition switch position |  |
|---|---|---|---|---|
| (+) |  | (–) | OFF | ON |
| Connector | Terminal (Wire color) | (–) | OFF | ON |
| M91 | 42 | Ground | Battery voltage | Battery voltage |
| M91 | 55 | Ground | Battery voltage | Battery voltage |
| M90 | 38 | Ground | 0 V | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness between BCM and fuse.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-85] WARNING CHIME › Power Supply and Ground Circuit Inspection › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect BCM connector.
3. Check continuity between BCM harness connector M91 terminal 52 and ground.
[Figure SKIA9667E. Text in the figure: DISCONNECT; H.S.; BCM connector.]
        **52 – Ground    : Continuity should exist.**
OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-85] WARNING CHIME › Meter Buzzer Circuit Inspection › 1. CHECK OPERATION OF METER BUZZER — 2007 350Z service manual, Driver Information System

1. Select “BUZZER” of “BCM” on CONSULT-III.
2. Perform “LIGHT WARN ALM”, “IGN KEY WARN ALM” or “SEAT BELT WARN ALM” of “ACTIVE TEST”.
Does meter buzzer beep?
  YES    >> GO TO 3.
  NO    >> GO TO 2.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-85] WARNING CHIME › Meter Buzzer Circuit Inspection › 2. CHECK UNIFIED METER AND A/C AMP. INPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Select “METER A/C AMP” on CONSULT-III.
2. With “DATA MONITOR”, confirm “BUZZER” under the condition of buzzer input. (Seat belt warning chime, turn signal lamp operate, etc.)
        **“BUZZER” Under the condition of buzzer input : ON**
        **Except above    : OFF**
OK or NG
  OK    >> Replace combination meter.
  NG    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-86] WARNING CHIME › Meter Buzzer Circuit Inspection › 3. CHECK BATTERY POWER SUPPLY OF COMBINATION METER — 2007 350Z service manual, Driver Information System

Check battery power supply of combination meter. Refer to DI-17, "Power Supply and Ground Circuit Inspection"  in combination meter. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair battery power supply circuit of combination meter.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-86] WARNING CHIME › Meter Buzzer Circuit Inspection › 4. CHECK BATTERY POWER SUPPLY OF UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

Check battery power supply of unified meter and A/C amp. Refer to DI-49, "Power Supply and Ground Circuit Inspection"  in unified meter and A/C amp. OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Repair battery power supply circuit of unified meter and A/C amp.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-86] WARNING CHIME › Driver Side Door Switch Signal Inspection › 1. CHECK BCM INPUT SIGNAL — 2007 350Z service manual, Driver Information System

With CONSULT-lII
1. Select “BCM”.
2. With “DATA MONITOR” of “BUZZER”, confirm “DOOR SW-DR” when the driver side door is operated.
        **“DOOR SW-DR” When driver side door is opened : ON**
        **When driver side door is closed    : OFF**
  **Without CONSULT-llI**
[Figure SKIA8220E. Text in the figure: CONNECT; H.S.; BCM connector.]
Check voltage between BCM harness connector B83 terminal 62 and ground.
        **62 – Ground When driver side door is opened : Approx. 0 V**
        **When driver side door is closed    : Approx. 5 V**
OK or NG
  OK    >> INSPECTION END
  NG    >> GO TO 2.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-86] WARNING CHIME › Driver Side Door Switch Signal Inspection › 2. CHECK DRIVER SIDE DOOR SWITCH CIRCUIT — 2007 350Z service manual, Driver Information System

1. Disconnect BCM connector and driver side door switch connector.
[Figure SKIA8472E. Text in the figure: DISCONNECT; Front door switch; H.S.; (Driver side) connector; BCM connector.]
2. Check continuity between BCM harness connector B83 terminal 62 and driver side door switch harness connector B17 terminal 1.
        **62 – 1    : Continuity should exist.**
3. Check continuity between BCM harness connector B4 terminal 62 (W) and ground.
        **62 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

Everyday words: beeping, chime with key in, seat belt buzzer.

# [DI-87] WARNING CHIME › Driver Side Door Switch Signal Inspection › 3. CHECK DRIVER SIDE DOOR SWITCH — 2007 350Z service manual, Driver Information System

Check driver side door switch. Refer to DI-90, "DRIVER SIDE DOOR SWITCH" . OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Replace driver side door switch.

Everyday words: beeping, chime with key in, seat belt buzzer.
