# [WW-43 to WW-48] REAR WIPER AND WASHER SYSTEM — CONSULT-III Function (BCM) — 2007 350Z service manual, Wiper, Washer and Horn — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WW (Wiper, Washer and Horn), WW-43 to WW-48 (WW.pdf pages 43–48), parts group 28710, Revision: 2006 November. Part 2 of 3 of the topic “REAR WIPER AND WASHER SYSTEM”.

In this file: CONSULT-III Function (BCM) (WW-43); Rear Wiper Does Not Operate (WW-43); Rear Wiper Does Not Return to Stop Position (WW-45); Only Rear Wiper ON Does Not Operate (WW-46); Only Rear Wiper INT Does Not Operate (WW-46); Wiper Does Not Wipe When Rear Washer Operates (WW-46); Rear Wiper Does Not Stop (WW-46); Removal and Installation of Rear Wiper Arm, Adjustment of Wiper Arms Stop Location (WW-46); Removal and Installation of Rear Wiper Motor (WW-47).

# [WW-43] REAR WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| BCM diagnosis position | Diagnosis mode | Description |
|---|---|---|
| WIPER | DATA MONITOR | Displays BCM input data in real time. |
| WIPER | ACTIVE TEST | Device operation can be checked by applying a drive signal to device. |

**DATA MONITOR**
**Display Item List**

| Monitor item | Contents |
|---|---|
| IGN ON SW “ON/OFF” | Displays “ignition switch ON (ON)/Other OFF or ACC (OFF)” status as judged from ignition switch signal. |
| IGN SW CAN “ON/OFF” | Displays “ignition switch ON (ON)/Other OFF or ACC (OFF)” status as judged from CAN communication signal. |
| FR WIPER HI “ON/OFF” | Displays “FRONT WIPER HI (ON)/Other (OFF)” status as judged from wiper switch signal. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-43] REAR WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Monitor item | Contents |
|---|---|
| FR WIPER LOW “ON/OFF” | Displays “FRONT WIPER LOW (ON)/Other (OFF)” status as judged from wiper switch signal. |
| FR WIPER INT “ON/OFF” | Displays “FRONT WIPER INT (ON)/Other (OFF)” status as judged from wiper switch signal. |
| FR WASHER SW “ON/OFF” | Displays “FRONT WASHER Switch (ON)/Other (OFF)” status as judged from wiper switch signal. |
| INT VOLUME “1 - 7” | Displays intermittent operation dial position setting (1 - 7) as judged from wiper switch signal. |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-43] REAR WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Monitor item | Contents |
|---|---|
| FR WIPER STOP “ON/OFF” | Displays “Stopped (ON)/Operating (OFF)” status as judged from auto-stop signal. |
| VEHICLE SPEED “km/h” | Displays vehicle speed status as judged from vehicle speed signal. |
| RR WIPER ON NOTE ¹ “ON/OFF” | Displays “Rear Wiper ON (ON)/Other (OFF)” status as judged from wiper switch signal. |
| RR WIPER INT NOTE ¹ “ON/OFF” | Displays “Rear Wiper INT (ON)/Other (OFF)” status as judged from wiper switch signal. |

# [WW-43] REAR WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › DATA MONITOR › Display Item List (continued) — 2007 350Z service manual, Wiper, Washer and Horn

(table continued)

| Monitor item | Contents |
|---|---|
| RR WASHER SW NOTE ¹ “ON/OFF” | Displays “Rear Washer Switch (ON)/Other (OFF)” status as judged from wiper switch signal. |
| RR WIPER STOP NOTE ¹ “ON/OFF” | Displays “Rear Wiper Stop (ON)/Other (OFF)” status, as judged from wiper switch signal. |
| RR WIPER STP2 NOTE ² “OFF” | — |

**NOTE:**
  1. Coupe models
  2. This item is displayed, but cannot be monitored.

# [WW-43] REAR WIPER AND WASHER SYSTEM › CONSULT-III Function (BCM) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Wiper, Washer and Horn

| Test item | Display on CONSULTIII screen | Description |
|---|---|---|
| Front wiper output | FR WIPER | With a certain operation (OFF, HI, LO, INT), front wiper can be operated. |
| Rear wiper outputNOTE | RR WIPER | Rear wiper can be operated by any ON−OFF operation |

**NOTE:**
Coupe models

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-43] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Operate › 1. CHECK CIRCUIT BETWEEN COMBINATION SWITCH AND BCM — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III DATA MONITOR
1. Select "RR WIPER ON" of BCM data monitor item.
2. With operating the wiper switch, check the monitor status.
  CHECK COMBINATION SWITCH
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 2.
  NG    >> Check combination switch (wiper switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-44] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Operate › 2. ACTIVE TEST — 2007 350Z service manual, Wiper, Washer and Horn

CONSULT-III ACTIVE TEST
1. Select "REAR WIPER" of BCM active test item.
2. With operating the test item, check that rear wiper operation.
  GO TO 3
Does rear wiper operate normally?
  YES    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NO    >> GO TO 3.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-44] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Operate › 3. CHECK BCM — 2007 350Z service manual, Wiper, Washer and Horn

With rear wiper switch ON, check voltage between rear wiper motor harness connector and ground.
[Figure PKIB1784E. Text in the figure: H.S.; Rear wiper; motor connector.]

| Terminals |  |  | Voltage (Approx.) |
|---|---|---|---|
| (+) |  | (-) | Voltage (Approx.) |
| Rear wiper motor connector | Terminal | Ground | Voltage (Approx.) |
| D106 | 4 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 5.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-44] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Operate › 4. CHECK GROUND CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure PKIA7055E. Text in the figure: DISCONNECT; H.S.; Rear wiper motor; connector.]
2. Disconnect rear wiper motor connector.
3. Check continuity between rear wiper motor harness connector and ground.

| Rear wiper motor connector | Terminal | Ground | Continuity |
|---|---|---|---|
| D106 | 1 | Ground | Yes |

OK or NG
  OK    >> Replace rear wiper motor. Refer to WW-47, "Removal
          and Installation of Rear Wiper Motor" .
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-45] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Operate › 5. CHECK REAR WIPER CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure PKIB5177E. Text in the figure: CoF; H.S.; Rear wiper motor; BCM connector; connector.]
2. Disconnect BCM connector and rear wiper motor connector.
3. Check continuity between BCM harness connector and rear wiper motor harness connector.

| BCM |  | Rear wiper motor |  | Continuity |
|---|---|---|---|---|
| Connector | Terminal | Connector | Terminal | Continuity |
| B83 | 70 | D106 | 4 | Yes |

4. Check continuity between BCM harness connector and ground.

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| B83 | 70 | Ground | No |

OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Repair harness or connector.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-45] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Return to Stop Position › 1. CHECK REAR WIPER MOTOR CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

With CONSULT-III
1. Select "RR WIPER STOP" of BCM data monitor item.
2. Make sure that “RR WIPER STOP”, turn ON-OFF linked with rear wiper switch operation.
  GO TO 2
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> GO TO 2.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-45] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Return to Stop Position › 2. CHECK REAR WIPER AUTO STOP CIRCUIT — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn ignition switch OFF.
[Figure PKIB5178E. Text in the figure: H.S.; Rear wiper motor; BCM connector; connector.]
2. Disconnect BCM connector and rear wiper motor connector.
3. Check continuity between BCM harness connector and rear wiper motor harness connector.

| BCM |  | Rear wiper motor |  | Continuity |
|---|---|---|---|---|
| Connector | Terminal | Connector | Terminal | Continuity |
| B83 | 59 | D106 | 2 | Yes |

4. Check continuity between BCM harness connector and ground.

| BCM connector | Terminal | Ground | Continuity |
|---|---|---|---|
| B83 | 59 | Ground | No |

5. Check continuity between rear wiper motor harness connector and ground.
[Figure PKIA7057E. Text in the figure: DISCONNECT; H.S.; Rear wiper motor; connector.]

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-45] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Return to Stop Position › 2. CHECK REAR WIPER AUTO STOP CIRCUIT (continued) — 2007 350Z service manual, Wiper, Washer and Horn

| Rear wiper motor connector | Terminal | Ground | Continuity |
|---|---|---|---|
| D106 | 1 | Ground | Yes |

OK or NG
  OK    >> GO TO 3.
  NG    >> Repair harness or connector.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Return to Stop Position › 3. CHECK REAR WIPER MOTOR SIGNAL — 2007 350Z service manual, Wiper, Washer and Horn

1. Connect BCM connector and rear wiper motor connector.
[Figure PKIA7058E. Text in the figure: CONNECT; H.S.; Rear wiper motor; connector.]
2. Turn ignition switch ON.
3. Check voltage between rear wiper motor harness connector terminal and ground while rear wiper motor is stopped and while it is operating.

| Terminals |  |  | Condition | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  | (-) | Condition | Voltage (Approx.) |
| Rear wiper motor connector | Terminal | (-) | Condition | Voltage (Approx.) |
| D106 | 2 | Ground | Wiper stopped | Battery voltage |
| D106 | 2 | Ground | Wiper operating | 0 V |

OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Replace rear wiper motor. Refer to BCS-17, "Removal and Installation of BCM" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Only Rear Wiper ON Does Not Operate — 2007 350Z service manual, Wiper, Washer and Horn

Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Only Rear Wiper INT Does Not Operate — 2007 350Z service manual, Wiper, Washer and Horn

Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Wiper Does Not Wipe When Rear Washer Operates — 2007 350Z service manual, Wiper, Washer and Horn

Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Rear Wiper Does Not Stop › 1. CHECK CIRCUIT BETWEEN COMBINATION SWITCH AND BCM — 2007 350Z service manual, Wiper, Washer and Horn

With CONSULT-III
1. Select “BCM” on CONSULT-III, and select “WIPER” on “SELECT TEST ITEM” screen.
2. Select “DATA MONITOR” on “SELECT DIAG MODE” screen. Make sure that “RR WIPER INT”, “RR WIPER ON”, and “RR WASHER SW” turn ON-OFF according to wiper switch operation.
  Without CONSULT-III
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NG    >> Check combination switch (wiper switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-46] REAR WIPER AND WASHER SYSTEM › Removal and Installation of Rear Wiper Arm, Adjustment of Wiper Arms Stop Location › REMOVAL — 2007 350Z service manual, Wiper, Washer and Horn

1. Turn rear wiper switch ON to operate wiper motor, and then turn rear wiper switch OFF (auto stop).
2. Remove rear wiper arm cap, and remove rear wiper arm nut.
3. Raise rear wiper arm, and remove rear wiper arm from the vehicle.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-47] REAR WIPER AND WASHER SYSTEM › Removal and Installation of Rear Wiper Arm, Adjustment of Wiper Arms Stop Location › INSTALLATION — 2007 350Z service manual, Wiper, Washer and Horn

1. Clean up the pivot area as shown in the figure. This will reduce possibility of rear wiper arm nut looseness.
[Figure SKIA0082J.]
2. Prior to rear wiper arm installation, turn rear wiper switch ON to operate wiper motor, and then turn rear wiper switch OFF (auto stop).
3. Lift the blade up and then set it down onto windshield glass surface to set the blade center to clearance “L” immediately.
[Figure PKIA1914E. Text in the figure: Molding; end.]
4. Tighten wiper arm nuts to specified torque.
        **Rear wiper arm nut [wrench symbol] : 15.2 N·m (1.6 kg-m, 11 ft-lb)**
5. Spray washer fluid. Turn rear wiper switch ON to operate wiper motor, and then turn rear wiper switch OFF (auto stop).
6. Make sure that wiper blade stop within clearance “L”.
        **Clearance “L”    : 30 ± 7.5 mm (1.181 ± 0.295 in)**
7. Install rear wiper arm caps.

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-47] REAR WIPER AND WASHER SYSTEM › Removal and Installation of Rear Wiper Motor — 2007 350Z service manual, Wiper, Washer and Horn

[Figure PKIB5009E: Rear wiper motor removal and installation: wiper arm cover, wiper blade, wiper arm, pivot cap and rear wiper motor with its mounting bolts. Tightening torques printed in this figure, matched to the fasteners they belong to:]

| Fastener / part | Tightening torque | Notes |
|---|---|---|
| Rear wiper arm nut (unnumbered nut on the pivot axis between cover wiper arm (no. 1 in the picture) and wiper arm (no. 3 in the picture)) | 15.2 N·m (1.5 kg-m, 11 ft-lb) |  |
| Rear wiper motor mounting bolts (unnumbered; 3 bolts drawn below rear wiper motor (no. 4 in the picture)) | 4.5 N·m (0.46 kg-m, 40 in-lb) |  |

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.

# [WW-48] REAR WIPER AND WASHER SYSTEM › Removal and Installation of Rear Wiper Motor (continued) — 2007 350Z service manual, Wiper, Washer and Horn

1. Cover wiper arm    2. Wiper blade    3. Wiper arm
  4. Rear wiper motor    5. Pivot cap
**REMOVAL**
1. Remove rear wiper arm. Refer to WW-46, "REMOVAL" .
[Figure PKIB1792E. Text in the figure: VOV; Rear wiper motor; : Bolts.]
2. Remove pivot cap.
3. Remove back door finisher lower. Refer to EI-48, "BACK DOOR FINISHER" .
4. Disconnect rear wiper motor connector.
5. Remove rear wiper motor mounting bolts and remove rear wiper motor from the vehicle.

# [WW-48] REAR WIPER AND WASHER SYSTEM › Removal and Installation of Rear Wiper Motor › INSTALLATION — 2007 350Z service manual, Wiper, Washer and Horn

1. Install rear wiper motor to the vehicle.
        **Rear wiper motor mounting bolts [dark wrench symbol] : 4.5 N·m (0.46 kg-m, 40 in-lb)**
2. Install pivot cap.
3. Connect rear wiper motor connector. Turn rear wiper switch ON to operate wiper motor, and then turn rear wiper switch OFF (auto stop).
4. Install back door finisher lower. Refer to EI-48, "BACK DOOR FINISHER" .
5. Install rear wiper arm and arm cap. Refer to WW-47, "INSTALLATION" .
**CAUTION:**
**Never drop the rear wiper motor nor cause it to interfere with other parts.**

Everyday words: wipers don't work, wiper motor, wiper arm nut, washer pump.
