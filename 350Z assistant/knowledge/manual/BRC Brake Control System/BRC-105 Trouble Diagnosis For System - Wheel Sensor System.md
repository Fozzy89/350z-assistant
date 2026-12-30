# [BRC-105 to BRC-111] TROUBLE DIAGNOSIS FOR SYSTEM — Wheel Sensor System — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-105 to BRC-111 (BRC.pdf pages 105–111), parts group 00000, Revision: 2006 November. Part 1 of 3 of the topic “TROUBLE DIAGNOSIS FOR SYSTEM”.

In this file: Wheel Sensor System (BRC-105); Engine System (BRC-107); VDC/TCS/ABS Control Unit 1 (BRC-107); Pressure Sensor System (BRC-108); Steering Angle Sensor System (BRC-110).

# [BRC-105] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System — 2007 350Z service manual, Brake Control System

After using the CONSULT-III SELF-DIAG RESULTS to determine the location of the malfunctioning wheel sensor, check all areas to determine the component to be replaced.
**CAUTION:**
• Do not measure the resistance value and also voltage between the sensor terminal with tester etc., because the sensor is an active sensor.
• Do not expand the terminal of the connector with a/the tester terminal stick, when it does the inspection with the tester.

# [BRC-105] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          FR RH SENSOR-1,-2
          FR LH SENSOR- 1,-2
          RR RH SENSOR-1,-2
          RR LH SENSOR-1,- 2
          ABS SENSOR [ABNORMAL SIGNAL]
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-105] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 2. CHECK TIRE — 2007 350Z service manual, Brake Control System

Check air pressure, wear, and size. Are air pressure, wear, and size within the standard values?
  YES    >> GO TO 3.
  NO    >> Adjust air pressure, or replace tire.

# [BRC-105] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 3. CHECK SENSOR AND SENSOR ROTOR — 2007 350Z service manual, Brake Control System

• Check the condition of the sensor mount (for looseness, etc.).
• Check the surface of the front sensor rotor rubber for damage.
• Check the rear sensor rotor for damage.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair wheel sensor mount or replace the sensor rotor.

# [BRC-105] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 4. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect VDC/TCS/ABS control unit connector and malfunctioning wheel sensor connector E42 (FR - LH) or E27 (FR - RH) or T5 (RR - RH, LH). Check the terminal to see if it is deformed, disconnected, loose, etc., and replace it if any non-standard condition is found.
2. Reconnect connectors, drive at a speed of approximately 30 km/h (19 MPH) or more for approximately 1minute, and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 5.

# [BRC-106] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 5. CHECK WHEEL SENSOR HARNESS — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect wheel sensor connector E42 (FR - LH), E27 (FR - RH), T5 (RR - RH, LH) and VDC/ TCS/ABS control unit connector B114.
[Figure SFIA3246E. Text in the figure: Wheel sensor; harness connector; T.S.; Front RH,LH; VDC / TCS / ABS control; unit harness connector; 8,10,11,12,13,14,15,16,28,29,; Rear.]
2. Check continuity between terminals. (Also check the continuity when the steering wheel is turned right and left and when the sensor harness inside the wheel well is moved.)

# [BRC-106] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 5. CHECK WHEEL SENSOR HARNESS (continued) — 2007 350Z service manual, Brake Control System

|  | Power system |  | Signal system |  | Ground system |  |
|---|---|---|---|---|---|---|
| Wheel | VDC/TCS/ABS control unit | Wheel sensor | VDC/TCS/ABS control unit | Wheel sensor | VDC/TCS/ABS control unit (signal) | VDC/TCS/ABS control unit (ground) |
| Front RH | 16 | 1 | 15 | 2 | 16, 15 | 28, 29 |
| Front LH | 10 | 1 | 8 | 2 | 10, 8 | 28, 29 |
| Rear RH | 12 | 1 | 11 | 2 | 12, 11 | 28, 29 |
| Rear LH | 14 | 3 | 13 | 4 | 14, 13 | 28, 29 |

        **Power system    : Continuity should exist.**
        **Signal system    : Continuity should exist.**
        **Ground system    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace harness and connector that have malfunction.

# [BRC-106] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 6. CHECK WHEEL SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Brake Control System

1. Disconnect malfunctioning wheel sensor connector.
[Figure SFIA3399E. Text in the figure: T.S.; Wheel sensor harness connector; Front; Rear.]
2. Turn ignition switch ON and check voltage between wheel sensor harness connector power supply terminal and ground.

| Wheel | Wheel sensor | Ground | Voltage |
|---|---|---|---|
| Front RH | 1 | — | 8 V or more |
| Front LH | 1 | — | 8 V or more |
| Rear RH | 1 | — | 8 V or more |
| Rear LH | 3 | — | 8 V or more |

OK or NG
  OK    >> Replace wheel sensor.
  NG    >> Replace ABS actuator and electric unit (control unit).

# [BRC-107] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Engine System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          ENGINE SIGNAL 1
          ENGINE SIGNAL 2
          ENGINE SIGNAL 3
          ENGINE SIGNAL 4
          ENGINE SIGNAL 5
          ENGINE SIGNAL 6
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-107] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Engine System › INSPECTION PROCEDURE › 2. CHECK ENGINE SYSTEM — 2007 350Z service manual, Brake Control System

1. Conduct an ECM self-diagnosis and repair or replace any non-standard items. Re-conduct the ECM self-diagnosis.
2. Re-conduct VDC/TCS/ABS control unit self-diagnosis.
OK or NG
  OK    >> INSPECTION END
  NG    >> Repair or replace any non-standard items. Re-conduct the self-diagnosis.

# [BRC-107] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › VDC/TCS/ABS Control Unit 1 › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          CONTROLLER FAILURE
Is the above displayed in the self-diagnosis display items?
  YES    >> Replace VDC/TCS/ABS control unit. Re-conduct the self-diagnosis.
  NO    >> INSPECTION END

# [BRC-108] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          PRESS SEN CIRCUIT
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-108] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 2. CHECK STOP LAMP SWITCH CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect stop lamp switch connector and VDC/TCS/ABS control unit connector and check the terminals for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Securely reconnect the connectors.
3. Start engine.
4. Repeat pumping brake pedal carefully several times, then perform self-diagnosis again.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-108] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 3. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Brake Control System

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

# [BRC-109] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 4. CHECK STOP LAMP SWITCH CIRCUIT — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect VDC/TCS/ABS control unit connector B114.
[Figure SFIA1896E. Text in the figure: DISCONNECT; T.S.; VDC / TCS / ABS control; unit harness connector.]
2. Check voltage between VDC/TCS/ABS control unit connector B114 terminal 48 and ground.

| VDC/TCS/ABS control unit | Ground | Measurement condition | Voltage |
|---|---|---|---|
| 48 | — | Brake pedal depressed. | Battery voltage (Approx. 12 V) |
| 48 | — | Brake pedal not depressed. | Approx. 0 V |

OK or NG
  OK    >> GO TO 5.
  NG    >> Open or short in harness. Repair or replace the harness.

# [BRC-109] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 5. CHECK PRESSURE SENSOR CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect VDC actuator connector E50 and VDC/TCS/ABS control unit connector, check terminals for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Reconnect the connectors and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 6.

# [BRC-109] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 6. CHECK PRESSURE SENSOR HARNESS — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect VDC actuator connector E50 and VDC/TCS/ABS control unit connector B114.
[Figure SFIA2444E. Text in the figure: DISCONNECT; T.S.; VDC actuator; harness connector; VDC / TCS / ABS control; unit harness connector; 67,68,69; 32,31,30.]
2. Check continuity between VDC/TCS/ABS control unit connector and VDC actuator connector.

| VDC/TCS/ABS control unit | VDC actuator | Continuity |
|---|---|---|
| 69 | 30 | Yes |
| 68 | 31 | Yes |
| 67 | 32 | Yes |

OK or NG
  OK    >> GO TO 7.
  NG    >> If the open or short in harness, repair or replace the harness.

# [BRC-109] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 7. CHECK PRESSURE SENSOR — 2007 350Z service manual, Brake Control System

1. Connect VDC actuator and VDC/TCS/ABS control unit connectors.
2. Conduct “DATA MONITOR” of the “PRESS SENSOR” to check if the status is normal.

| Condition | Data monitor display |
|---|---|
| When brake pedal is depressed. | − 40 – 300 bar |
| When brake pedal is released. | Approx. 0 bar |

# [BRC-110] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Pressure Sensor System › INSPECTION PROCEDURE › 7. CHECK PRESSURE SENSOR (continued) — 2007 350Z service manual, Brake Control System

OK or NG
  OK    >> INSPECTION END
  NG    >> If the pressure sensor is damaged or malfunctioning, replace the VDC actuator (pressure sensor it
          built in).

# [BRC-110] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Steering Angle Sensor System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          ST ANG SEN CIRCUIT
Is the above displayed in the self-diagnosis item?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-110] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Steering Angle Sensor System › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect steering angle sensor connector and VDC/TCS/ABS control unit connector and check terminals for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Reconnect the connectors and then preform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-110] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Steering Angle Sensor System › INSPECTION PROCEDURE › 3. CHECK STEERING ANGLE SENSOR HARNESS — 2007 350Z service manual, Brake Control System

1. Check CAN communication system. Refer to BRC-122, "CAN Communication System" .
2. Turn ignition switch OFF and disconnect steering angle sensor connector M22 and VDC/TCS/ABS control unit connector B114.
[Figure SFIA2445E. Text in the figure: DISCONNECT; T.S.; Steering; angle sensor; VDC / TCS / ABS control; harness connector; unit harness connector.]
3. Check continuity between VDC/TCS/ABS control unit connector terminal 2 and steering angle sensor connector terminal 3.

| VDC/TCS/ABS control unit | Steering angle sensor | Continuity |
|---|---|---|
| 2 | 3 | Yes |

OK or NG
  OK    >> GO TO 4.
  NG    >> If the open or short in harness, repair or replace the har-
          ness.

# [BRC-110] TROUBLE DIAGNOSIS FOR SYSTEM [VDC/TCS/ABS] › Steering Angle Sensor System › INSPECTION PROCEDURE › 4. CHECK DATA MONITOR — 2007 350Z service manual, Brake Control System

1. Connect steering angle sensor and VDC/TCS/ABS control unit connectors.
2. Conduct “DATA MONITOR” of the “STR ANGLE SIG” to check if the status is normal.

| Steering condition | Data monitor |
|---|---|
| Straight-ahead | Approx. 0° |
| Turn wheel to the right by 90 ° | Approx. + 90° |
| Turn wheel to the left by 90 ° | Approx. - 90° |

OK or NG
  OK    >> Re-conduct VDC/TCS/ABS control unit self-diagnosis.
  NG    >> Replace spiral cable (steering angle sensor) and adjust neutral position of steering angle sensor.
          Refer to BRC-79, "Adjustment of Steering Angle Sensor Neutral Position" .
