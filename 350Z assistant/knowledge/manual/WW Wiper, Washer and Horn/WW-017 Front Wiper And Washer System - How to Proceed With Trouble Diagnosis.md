# [WW-17 to WW-22] FRONT WIPER AND WASHER SYSTEM — How to Proceed With Trouble Diagnosis — 2007 350Z service manual, Wiper, Washer and Horn — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WW (Wiper, Washer and Horn), WW-17 to WW-22 (WW.pdf pages 17–22), parts group 28810, Revision: 2006 November. Part 3 of 5 of the topic “FRONT WIPER AND WASHER SYSTEM”.

In this file: How to Proceed With Trouble Diagnosis (WW-17); Preliminary Check (WW-18); CONSULT-III Function (BCM) (WW-19); CONSULT-III Function (IPDM E/R) (WW-20); Front Wiper Does Not Operate (WW-21).

# [WW-17] FRONT WIPER AND WASHER SYSTEM › How to Proceed With Trouble Diagnosis — 2007 350Z service manual, Wiper, Washer and Horn

1. Confirm the symptoms and customer complaint.
2. Understand operation description and function description. Refer to WW-4, "System Description" .
3. Perform preliminary check. Refer to WW-18, "Preliminary Check" .
4. Check symptom and repair or replace the cause of malfunction.
5. Does the front wiper and washer operate normally? If YES, GO TO 6. If NO, GO TO 4.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

(NOT THE END: step 6 and the rest are on [WW-18]. Search for them before giving this procedure.)

# [WW-18] FRONT WIPER AND WASHER SYSTEM › How to Proceed With Trouble Diagnosis (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(Steps 1 to 5 come before this, on [WW-17].)

6. INSPECTION END

# [WW-18] FRONT WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 1. CHECK FUSES AND FUSIBLE LINK — 2007 350Z service manual, Wiper, Washer and Horn

Check for blown fuses and fusible link.

| Unit | Power source | Fuse and fusible link No. |
|---|---|---|
| Front washer pump | Ignition switch ON or START | 84 |
| Front wiper motor, front wiper relay, front wiper HI relay | Battery | 73 |
| BCM | Battery | F |
| BCM | Battery | 18 |
| BCM | Ignition switch ON or START | 1 |

Refer to WW-11, "Wiring Diagram — WIPER —" . OK or NG
  OK    >> GO TO 2
  NG    >> If fuse is blown, be sure to eliminate the cause of malfunction before installing new fuse, Refer to
          PG-4, "POWER SUPPLY ROUTING CIRCUIT" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-18] FRONT WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure PKIB5199E. Text in the figure: COFF; H.S.; BCM connector.]
2. Disconnect BCM connector.
3. Check voltage between BCM harness connector terminal and ground.

| Terminals |  |  | Ignition switch position |  |
|---|---|---|---|---|
| (+) |  | (-) | OFF | ON |
| BCM connector | Terminal | (-) | OFF | ON |
| M90 | 38 | Ground | Approx. 0 V | Battery voltage |
| M91 | 42 | Ground | Battery voltage | Battery voltage |
| M91 | 55 | Ground | Battery voltage | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-18] FRONT WIPER AND WASHER SYSTEM › Preliminary Check › CHECK POWER SUPPLY AND GROUND CIRCUIT › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

Check continuity between BCM harness connector and ground.
[Figure PKIB5198E. Text in the figure: H.S.; BCM connector.]

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M91 | 52 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-19] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnosis position | Diagnosis mode | Description |
|---|---|---|
| WIPER | WORK SUPPORT | Changes the setting for each function. |
| WIPER | DATA MONITOR | Displays BCM input data in real time. |
| WIPER | ACTIVE TEST | Device operation can be checked by applying a drive signal to device. |
| BCM | SELF-DIAG RESULTS | BCM performs self-diagnosis of CAN communication. |
| BCM | CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-19] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › WORK SUPPORT › Display Item List — 2007 350Z service manual, Wiper, Washer and Horn

| Item | Description | CONSULT-III | Factory setting |
|---|---|---|---|
| WIPER SPEED SETTING | Vehicle speed sousing type wiper control mode can be changed in this mode. Vehicle speed sousing type wiper control mode between two ON/OFF. | ON | — |
| WIPER SPEED SETTING | Vehicle speed sousing type wiper control mode can be changed in this mode. Vehicle speed sousing type wiper control mode between two ON/OFF. | OFF | × |

**NOTE:**
Regarding wiper speed setting, if the BCM set value is initialized by the use of CONSULT-III work support, then set it individually to OFF after the initialization because it is automatically set to ON by initializing CON- SULT-III.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-19] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List — 2007 350Z service manual, Wiper, Washer and Horn

| Monitor item | Contents |
|---|---|
| IGN ON SW “ON/OFF” | Displays “ignition switch ON (ON)/Other OFF or ACC (OFF)” status as judged from ignition switch signal. |
| IGN SW CAN “ON/OFF” | Displays “ignition switch ON (ON)/Other OFF or ACC (OFF)” status as judged from CAN communication signal. |
| FR WIPER HI “ON/OFF” | Displays “FRONT WIPER HI (ON)/Other (OFF)” status as judged from wiper switch signal. |
| FR WIPER LOW “ON/OFF” | Displays “FRONT WIPER LOW (ON)/Other (OFF)” status as judged from wiper switch signal. |
| FR WIPER INT “ON/OFF” | Displays “FRONT WIPER INT (ON)/Other (OFF)” status as judged from wiper switch signal. |
| FR WASHER SW “ON/OFF” | Displays “FRONT WASHER Switch (ON)/Other (OFF)” status as judged from wiper switch signal. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-19] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Monitor item | Contents |
|---|---|
| INT VOLUME “1 - 7” | Displays intermittent operation dial position setting (1 - 7) as judged from wiper switch signal. |
| FR WIPER STOP “ON/OFF” | Displays “Stopped (ON)/Operating (OFF)” status as judged from auto-stop signal. |
| VEHICLE SPEED “km/h” | Displays vehicle speed status as judged from vehicle speed signal. |
| RR WIPER ON NOTE ¹ “ON/OFF” | Displays “Rear Wiper ON (ON)/Other (OFF)” status as judged from wiper switch signal. |
| RR WIPER INT NOTE ¹ “ON/OFF” | Displays “Rear Wiper INT (ON)/Other (OFF)” status as judged from wiper switch signal. |
| RR WASHER SW NOTE ¹ “ON/OFF” | Displays “Rear Washer Switch (ON)/Other (OFF)” status as judged from wiper switch signal. |
| RR WIPER STOP NOTE ¹ “ON/OFF” | Displays “Rear Wiper Stop (ON)/Other (OFF)” status, as judged from wiper switch signal. |

# [WW-19] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Monitor item | Contents |
|---|---|
| RR WIPER STP2 NOTE ² “OFF” | — |

**NOTE:**
  1. Coupe models
  2. This item is displayed, but cannot be monitored.
**ACTIVE TEST**
**Display Item List**

| Test item | Display on CONSULT-III screen | Description |
|---|---|---|
| Front wiper output | FR WIPER | With a certain operation (OFF, HI, LO, INT), front wiper can be operated. |

  Rear wiper output NOTE    RR WIPER    Rear wiper can be operated by ON−OFF operation.

# [WW-20] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › ACTIVE TEST › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

**NOTE:**
Coupe models

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-20] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (IPDM E/R) — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| Diagnosis Mode | Description |
|---|---|
| SELF−DIAG RESULTS | Refer to PG-18, "SELF-DIAG RESULTS" . |
| DATA MONITOR | The input/output data of IPDM E/R is displayed in real time. |
| CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |
| ACTIVE TEST | IPDM E/R sends a drive signal to electronic components to check their operation. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-20] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Signals, Main Signals, Selection From Menu — 2007 350Z service manual, Wiper, Washer and Horn

| Item name | CONSULT-III screen display | Display or unit | Monitor item selection |  |  | Description |
|---|---|---|---|---|---|---|
| Item name | CONSULT-III screen display | Display or unit | ALL SIGNALS | MAIN SIGNALS | SELECTION FROM MENU | Description |
| FR wiper request | FR WIP REQ | STOP/LOW/HI | × | × | × | Signal status input from BCM |
| Wiper auto stop | WIP AUTO STOP | ACT P/STOP P | × | × | × | Output status of IPDM E/R |
| Wiper protection | WIP PROT | OFF/Block | × | × | × | Control status of IPDM E/R |

**NOTE:**
Perform monitoring of IPDM E/R data with ignition switch ON. When ignition switch is at ACC, the display may not be correct.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-20] FRONT WIPER AND WASHER SYSTEM › CONSULT-III Function (IPDM E/R) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Wiper, Washer and Horn

| Test item | CONSULT-III screen display | Description |
|---|---|---|
| Front wiper (HI, LO) output | FR WIPER | With a certain operation (OFF, HI ON, LO ON), front wiper relay (and/or front wiper high relay) can be operated. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-21] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate — 2007 350Z service manual, Wiper, Washer and Horn

**CAUTION:**
**During IPDM E/R fail-safe control, front wipers may not operate. Refer to PG-16, "CAN COMMUNICA- TION LINE CONTROL"  in “PG IPDM E/R” to make sure that it is not in fail-safe status.**

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-21] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 1. ACTIVE TEST — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III ACTIVE TEST
1. Select "FRONT WIPER" of IPDM E/R active test item.
2. With operating the test item, check that front wiper LO and HI operation.
  IPDM E/R AUTO ACTIVE TEST
1. Start up auto active test. Refer to PG-20, "Auto Active Test" .
2. With operating the test item, check that front wiper LO and HI operation.
Does front wiper operate normally?
  YES    >> GO TO 5.
  NO    >> GO TO 2.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-21] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 2. CHECK FRONT WIPER CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure SKIB7682E. Text in the figure: H.S.; T.S..]
2. Disconnect IPDM E/R connector and front wiper motor connector.
3. Check continuity between IPDM E/R harness connector (A) and front wiper motor harness connector (B).

| A |  | B |  | Continuity |
|---|---|---|---|---|
| Connector | Terminal | Connector | Terminal | Continuity |
| E7 | 21 | E52 | 3 | Yes |
| E7 | 31 | E52 | 2 | Yes |

4. Check continuity between IPDM E/R harness connector (A) and Ground.

| A |  | Ground | Continuity |
|---|---|---|---|
| Connector | Terminal | Ground | Continuity |
| E7 | 21 | Ground | No |
| E7 | 31 | Ground | No |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-21] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

Check continuity between front wiper motor harness connector and ground.
[Figure SKIB7683E. Text in the figure: COFF; T.S..]

| Front wiper motor connector | Terminal | Ground | Continuity |
|---|---|---|---|
| E52 | 4 | Ground | Yes |

OK or NG
  OK    >> GO TO 4.
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-22] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 4. CHECK IPDM E/R — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III ACTIVE TEST
1. Connect IPDM E/R connector and front wiper motor connector.
[Figure SKIA5298E. Text in the figure: CONNECT; H.S.; IPDM E/R connector.]
2. Select "FRONT WIPER" of IPDM E/R active test item.
3. With operating the test item, check voltage between IPDM E/R harness connector and ground.

| Terminals |  |  | Condition | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  | (-) | Condition | Voltage (Approx.) |
| IPDM E/R connector | Terminal | (-) | Condition | Voltage (Approx.) |
| E7 | 21 | Ground | Stopped | 0 V |
| E7 | 21 | Ground | LO operation | Battery voltage |
| E7 | 31 | Ground | Stopped | 0 V |
| E7 | 31 | Ground | HI operation | Battery voltage |

  IPDM E/R AUTO ACTIVE TEST
1. Connect IPDM E/R connector and front wiper motor connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

(NOT THE END: step 2 and the rest are on [WW-22]. Search for them before giving this procedure.)

# [WW-22] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 4. CHECK IPDM E/R (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(Step 1 comes before this, on [WW-22].)

2. Start up auto active test. Refer to PG-20, "Auto Active Test" .
3. With operating the test item, check voltage between IPDM E/R harness connector and ground.

| Terminals |  |  | Condition | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  | (-) | Condition | Voltage (Approx.) |
| IPDM E/R connector | Terminal | (-) | Condition | Voltage (Approx.) |
| E7 | 21 | Ground | Stopped | 0 V |
| E7 | 21 | Ground | LO operation | Battery voltage |
| E7 | 31 | Ground | Stopped | 0 V |
| E7 | 31 | Ground | HI operation | Battery voltage |

OK or NG
  OK    >> Replace front wiper motor. Refer to WW-31, "Disassembly and Assembly Front Wiper Motor and
          Linkage" .
  NG    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .

# [WW-22] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 5. CHECK CIRCUIT BETWEEN COMBINATION SWITCH AND BCM — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III DATA MONITOR
1. Select “FR WIPER INT”, “FR WIPER LOW”, and “FR WIPER HI” of BCM data monitor item.
2. With operating the wiper switch, check the monitor status.
  CHECK COMBINATION SWITCH
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> Check combination switch (wiper switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-22] FRONT WIPER AND WASHER SYSTEM › Front Wiper Does Not Operate › 6. CHECKING CAN COMMUNICATIONS BETWEEN BCM AND IPDM E/R — 2007 350Z service manual, Wiper, Washer and Horn

Perform self-diagnosis for “BCM” with CONSULT-III. Display of self-diagnosis results
  NO DTC>> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" . CAN COMM CIRCUIT>> Refer to BCS-16, "CAN Communication Inspection Using CONSULT-III (Self-Diag-
          nosis)" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.
