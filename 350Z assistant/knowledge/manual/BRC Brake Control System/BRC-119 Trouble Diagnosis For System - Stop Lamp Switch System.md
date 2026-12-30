# [BRC-119 to BRC-124] TROUBLE DIAGNOSIS FOR SYSTEM — Stop Lamp Switch System — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-119 to BRC-124 (BRC.pdf pages 119–124), parts group 00000, Revision: 2006 November. Part 3 of 3 of the topic “TROUBLE DIAGNOSIS FOR SYSTEM”.

In this file: Stop Lamp Switch System (BRC-119); VDC/TCS/ABS Control Unit Power and Ground Systems (BRC-120); VDC/TCS/ABS Control Unit 2 (BRC-121); Brake Fluid Level Switch System (BRC-121); CAN Communication System (BRC-122); Component Inspection (BRC-122).

# [BRC-119] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          STOP LAMP SW
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-119] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect stop lamp switch connector and VDC/TCS/ABS control unit connector and check the terminals for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Securely reconnect the connectors.
3. Start engine.
4. Repeat pumping brake pedal carefully several times, then perform self-diagnosis again.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-119] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 3. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect stop lamp switch connector E111.
[Figure SFIA3390E. Text in the figure: T.S.; Stop lamp switch connector.]
2. Disconnect stop lamp switch connector
3. Check continuity between stop lamp switch connector terminal 3 and 4.

| Stop lamp switch | Condition | Continuity |
|---|---|---|
| 3 – 4 | Release stop lamp switch (When brake pedal is depressed.) | Yes |
| 3 – 4 | Push stop lamp switch (When brake pedal is released.) | No |

OK or NG
  OK    >> GO TO 4.
  NG    >> Replace stop lamp switch. Refer to BR-8, "Components" .

# [BRC-120] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 4. CHECK STOP LAMP SWITCH CIRCUIT — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect VDC/TCS/ABS control unit connector B114.
[Figure SFIA1896E. Text in the figure: DISCONNECT; T.S.; VDC / TCS / ABS control; unit harness connector.]
2. Check voltage between VDC/TCS/ABS control unit connector B114 terminal 48 and ground.

| VDC/TCS/ABS control unit | Ground | Measurement condition | Voltage |
|---|---|---|---|
| 48 | — | Brake pedal depressed. | Battery voltage (Approx. 12 V) |
| 48 | — | Brake pedal not depressed. | Approx. 0 V |

OK or NG
  OK    >> Connect the connectors and conduct a VDC/TCS/ABS control unit self-diagnosis.
  NG    >> Open or short in harness. Repair or replace the harness.

# [BRC-120] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit Power and Ground Systems › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          BATTERY VOLTAGE [ABNORMAL]
Is the above displayed in the self-diagnosis item?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-120] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit Power and Ground Systems › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect VDC/TCS/ABS control unit connector and check the terminal for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Securely reconnect the connector and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-121] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit Power and Ground Systems › INSPECTION PROCEDURE › 3. CHECK VDC/TCS/ABS CONTROL UNIT POWER AND GROUND CIRCUIT — 2007 350Z service manual, Brake Control System

1. Disconnect VDC/TCS/ABS control unit connector B114.
[Figure SFIA1903E. Text in the figure: DISCONNECT; T.S.; VDC / TCS / ABS control; unit harness connector.]
2. With the ignition switch turned on and off, check voltage between VDC/TCS/ABS control unit connector and ground.

| Signal name | VDC/TCS/ABS control unit | Ground | Voltage |
|---|---|---|---|
| Power supply | 1 | — | Battery voltage (Approx. 12 V) |

3. Check continuity between VDC/TCS/ABS control unit and ground.
[Figure SFIA1897E. Text in the figure: DISCONNECT; T.S.; VDC / TCS / ABS control; unit harness connector; 28,29.]

| Signal name | VDC/TCS/ABS control unit | Ground | Continuity |
|---|---|---|---|
| Ground | 28, 29 | — | Yes |

OK or NG
  OK    >> Check battery (terminal looseness, low voltage, etc.) For

# [BRC-121] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit Power and Ground Systems › INSPECTION PROCEDURE › 3. CHECK VDC/TCS/ABS CONTROL UNIT POWER AND GROUND CIRCUIT (continued) — 2007 350Z service manual, Brake Control System

any non-standard condition. If any non-standard condition exists, recharge or replace battery as necessary.
  NG    >> The corresponding harness circuit is open or shorted.
          Repair the circuit.

# [BRC-121] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit 2 › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          EMERGENCY BRAKE
When any item other than “EMERGENCY BRAKE” is indicated in self-diagnosis display, follow the instructions below.
**CAUTION:**
**“EMERGENCY BRAKE” is indicated when control unit itself is detected as an error. If this display item is indicated, replace control unit.**
Is the above displayed in the self-diagnosis display items?
  YES    >> Replace VDC/TCS/ABS control unit and re-conduct the self-diagnosis.
  NO    >> INSPECTION END

# [BRC-121] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Brake Fluid Level Switch System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

1. Check brake reservoir tank fluid level. If the level is low, add brake fluid.
2. Erase the self-diagnosis results and check self-diagnosis results.
          Self-diagnosis results
          BR FLUID LEVEL LOW
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-122] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Brake Fluid Level Switch System › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect brake fluid level switch connector and VDC/TCS/ABS control unit connector and check terminal for deformation, disconnection, looseness, and so on. If there is any non-standard condition, repair or replace the terminal.
2. Securely reconnect the connectors and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-122] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Brake Fluid Level Switch System › INSPECTION PROCEDURE › 3. CHECK HARNESS BETWEEN THE BRAKE FLUID LEVEL SWITCH AND THE VDC/TCS/ABS CON- TROL UNIT — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect brake fluid level switch connector, VDC/TCS/ABS control unit, connectors.
[Figure SFIA1898E. Text in the figure: DISCONNECT; T.S.; Brake fluid level; switch; VDC / TCS / ABS control; unit harness connector.]
2. Check continuity between brake fluid level switch connector E44 and VDC/TCS/ABS control unit connector B114.

| VDC/TCS/ABS control unit | Brake fluid level switch | Continuity |
|---|---|---|
| 40 | 1 | Yes |
| 40 | Ground | No |
| Ground | 2 | Yes |

OK or NG
  OK    >> Connect connectors and conduct a VDC/TCS/ABS con-
          trol unit self-diagnosis.
  NG    >> If the open or short in harness, repair or replace the harness.

# [BRC-122] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › CAN Communication System › INSPECTION PROCEDURE › 1. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF, disconnect the VDC/TCS/ABS control unit connector, and check the terminal for deformation, disconnection, looseness, and so on. If there is a malfunction, repair or replace the terminal.
2. Reconnect connector to perform self-diagnosis.
Is “CAN COMM CIRCUIT” displayed in the self-diagnosis display items?
  YES    >> Print out the self-diagnostic results, and refer to LAN-48, "CAN System Specification Chart" .
  NO    >> Connector terminal connection is loose, damaged, open, or shorted.

# [BRC-122] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Component Inspection › VDC OFF SWITCH — 2007 350Z service manual, Brake Control System

• Turn ignition switch OFF, and disconnect the VDC OFF switch connector M9, and check the continuity between terminals 1 and 2.
[Figure SFIA1899E. Text in the figure: DISCONNECT; T.S.; VDC OFF switch connector; 4321.]
        **1 - 2    :Continuity should exist when pushing the**
          **switch. continuity should not exist when releasing the switch.**

# [BRC-123] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Component Inspection › ABS MOTOR RELAY AND ACTUATOR RELAY — 2007 350Z service manual, Brake Control System

• Turn ignition switch OFF and disconnect the VDC relay box connector E47, E48, E222.
[Figure PFIA0287E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: VDC RELAY BOX; MOTOR RELAY; SOLENOID; VALVE RELAY; UNIT; CONTROL; C/TCS/ABS; VDC ACTUATOR; FRIN; FROUT; FLIN; VD; FLOUT; ee; RRIN; RROUT; RLIN; RLOUT.]
• Apply a voltage of 12 V between the ABS motor relay terminal 8 and the actuator relay terminal 7 and then check the continuity between the following terminals.

| ABS motor relay | Between terminal 4 to 10 | Continuity should exist. |
|---|---|---|
| Actuator relay | Between terminal 9 to 12 | Continuity should exist. |

# [BRC-123] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Component Inspection › VDC/TCS/ABS ACTUATOR › Actuator Operation Inspection — 2007 350Z service manual, Brake Control System

1. Turn ignition switch ON, apply a voltage of 12 V between the relay box terminal 5 and 8, use an oscilloscope to measure the motor voltage at this time (between terminal 11 and the ground), and check the motor reverse voltage occurrence time when operation is stopped.
[Figure SFIA1900E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: BAT; VDC relay box; Motor; relay; Connectors; 721; Oscilloscope; Motor reverse voltage; occasioned time; Conductivity times of; motor relay; 12V; ov.]
        **Motor counter-electromotive force duration:**
          **0.1 second or more**
**CAUTION:**
• The above check should be performed after motor relay unit inspection to make sure relay operates normally.
• To prevent overheating, do not drive actuator motor more than 4 seconds.

# [BRC-123] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Component Inspection › VDC/TCS/ABS ACTUATOR › Actuator Operation Inspection (continued) — 2007 350Z service manual, Brake Control System

• The motor reverse voltage occurrence time is standard when the battery voltage is 12 V and the air temperature is 20°C (68°F), and this time is a little shorter when the battery voltage is low or the air temperature is low.
